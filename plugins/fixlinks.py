"""
/fixlinks [apply]  (owner only)

Rewrites links to posts of the OLD channel into links to the matching posts
of the NEW channel (the destination set via /settings -> Set Chat ID).

Matching is done by the first caption line of each media post (for example
"2. Basics Histology and Physiology of Bones yw .mp4"), which is identical in
both channels. Without `apply` it is a dry run that only reports what it would
change.
"""
import asyncio
import re

from pyrogram import filters
from pyrogram.errors import FloodWait

from config import OWNER_ID
from shared_client import app as X
from utils.func import get_user_data_key
from plugins.batch import get_uclient, get_ubot, UB

OLD_CHANNEL_ID = -1003902548927  # source channel the content was copied from


def _norm_key(caption):
    if not caption:
        return None
    lines = [ln for ln in caption.strip().splitlines() if ln.strip()]
    if not lines:
        return None
    return re.sub(r"\s+", " ", lines[0]).strip().lower()


async def _history(client, chat_id):
    async for msg in client.get_chat_history(chat_id):
        yield msg


async def _safe_edit(call, *args, **kwargs):
    for _ in range(5):
        try:
            return await call(*args, **kwargs)
        except FloodWait as e:
            await asyncio.sleep(e.value + 1)
    return None


@X.on_message(filters.command("fixlinks") & filters.private)
async def fixlinks_cmd(c, m):
    uid = m.from_user.id
    if uid not in OWNER_ID:
        await m.reply_text("Owner only.")
        return

    apply_changes = len(m.command) > 1 and m.command[1].lower() == "apply"
    new_raw = await get_user_data_key(uid, "chat_id", None)
    if not new_raw:
        await m.reply_text("Set the destination first (/settings -> Set Chat ID).")
        return
    new_chat = int(str(new_raw).split("/")[0])
    old_short = str(OLD_CHANNEL_ID)[4:]  # 3902548927
    new_short = str(new_chat)[4:]  # 4340859781

    status = await m.reply_text("Starting... " + ("APPLY mode" if apply_changes else "dry run"))
    ubot = await get_ubot(uid)
    uc = await get_uclient(uid)
    if not uc or not ubot:
        await status.edit("Missing login. Use /login and /setbot first.")
        return
    try:
        async for _ in uc.get_dialogs(limit=200):
            pass
    except Exception:
        pass

    # 1) key -> id maps for both channels
    old_keys, new_keys = {}, {}
    dup_old, dup_new = set(), set()

    count = 0
    async for msg in _history(uc, OLD_CHANNEL_ID):
        count += 1
        k = _norm_key(msg.caption) if msg.media else None
        if k:
            if k in old_keys:
                dup_old.add(k)
            old_keys[k] = msg.id
        if count % 500 == 0:
            await _safe_edit(status.edit, f"Reading old channel... {count}")
    await _safe_edit(status.edit, f"Old channel read: {count} posts, {len(old_keys)} keyed. Reading new channel...")

    count_new = 0
    new_link_msgs = []
    link_re = re.compile(r"(?:https?://)?t\.me/c/" + old_short + r"/(\d+)")
    async for msg in _history(uc, new_chat):
        count_new += 1
        k = _norm_key(msg.caption) if msg.media else None
        if k:
            if k in new_keys:
                dup_new.add(k)
            new_keys[k] = msg.id
        body = msg.text.markdown if msg.text else (msg.caption.markdown if msg.caption else "")
        if body and link_re.search(body):
            new_link_msgs.append(msg)
        if count_new % 500 == 0:
            await _safe_edit(status.edit, f"Reading new channel... {count_new}")

    old_to_new = {}
    for k, old_id in old_keys.items():
        if k in dup_old or k in dup_new or k not in new_keys:
            continue
        old_to_new[old_id] = new_keys[k]

    # 2) rewrite
    fixed, partial, failed, unresolved = 0, 0, 0, []
    for msg in new_link_msgs:
        is_text = bool(msg.text)
        body = msg.text.markdown if is_text else msg.caption.markdown
        missing_here = []

        def repl(mo):
            old_id = int(mo.group(1))
            new_id = old_to_new.get(old_id)
            if not new_id:
                missing_here.append(old_id)
                return mo.group(0)
            return f"https://t.me/c/{new_short}/{new_id}"

        new_body = link_re.sub(repl, body)
        if missing_here:
            unresolved.extend(missing_here)
        if new_body == body:
            failed += 1
            continue
        if missing_here:
            partial += 1
        else:
            fixed += 1
        if not apply_changes:
            continue
        ok = None
        for cl in (ubot, uc):
            try:
                if is_text:
                    ok = await _safe_edit(cl.edit_message_text, new_chat, msg.id, new_body)
                else:
                    ok = await _safe_edit(cl.edit_message_caption, new_chat, msg.id, new_body)
            except Exception:
                ok = None
            if ok:
                break
        if not ok:
            failed += 1
        await asyncio.sleep(1.2)

    summary = (
        f"{'APPLIED' if apply_changes else 'DRY RUN'}\n"
        f"Old channel posts: {count} (keyed {len(old_keys)}, dup keys {len(dup_old)})\n"
        f"New channel posts: {count_new} (keyed {len(new_keys)}, dup keys {len(dup_new)})\n"
        f"Old->new matches: {len(old_to_new)}\n"
        f"Posts with old links: {len(new_link_msgs)}\n"
        f"Fully fixable: {fixed} | partially: {partial} | no change/failed: {failed}\n"
        f"Unresolved old ids (first 20): {sorted(set(unresolved))[:20]}"
    )
    await _safe_edit(status.edit, summary)
