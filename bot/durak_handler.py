from __future__ import annotations

import json
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Optional

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

TEXTS = {
    "kaa": {
        "choose_lang": "🌐 Tildi tańlań / Tilni tanlang / Выберите язык / Choose language:",
        "lang_saved": "✅ Til tańlandı: Qaraqalpaqsha!\n\nToparda jańa oyın baslaw ushın /durak buyrıǵın jiberiń.",
        "open_host": "👑 Oyındı ashıw (xojayın)",
        "open_game": "🃏 Oyındı ashıw",
        "role_host_dm": "👑 Siz bul oyınnıń xojayınısız",
        "role_player_dm": "🎮 Siz oyınǵa qosıldıńız",
        "tap_below_dm": "Tómendegi túymeni basıp Telegram ishinde stoldı ashıń 👇",
        "not_enabled": "❌ Bul chatta /durak buyrıǵı islemeydi.",
        "create_fail": "❌ Oyın jaratıwda qátelik júz berdi:",
        "game_post": "🃏 <b>Durak oyını!</b>\n\n🆔 Oyın kodı: <code>{game_id}</code>\n👑 Xojayın: {host}\n\n👇 Óz túymeńizdi basıń:",
        "btn_host": "👑 Xojayın (tek jaratıwshı)",
        "btn_join": "🎮 Oyınshı bolıp qosılıw",
        "only_creator": "Bul túymeni tek oyındı jaratqan adam basa aladı.",
        "you_creator": "Siz oyın jaratıwshısız — 👑 Xojayın túymesin basıń.",
        "check_dm": "Bot penen jeke chatqa (DM) ótiń 📩",
        "joined_chat": "{icon} {name} oyınǵa qosıldı",
        "open_dm_btn": "📩 Botta ashıw (DM)",
        "open_dm_msg": "{name}, Telegram ishinde oynaw ushın bottı jeke chatta ashıń 👇",
        "role_host_short": "👑 Xojayın",
        "role_player_short": "🎮 Oyınshı",
        "tap_short": "Oyın kodı: <code>{game_id}</code>\n\nTómendegi túymeni basıń 👇",
        "welcome_pm": (
            "Sálem! Men kóp oyınshılı <b>Durak</b> oyını botıman.\n\n"
            "🃏 Toparǵa qosıp, jańa stol ashıw ushın <b>/durak</b> buyrıǵın jiberiń.\n"
            "🌐 Tildi ózgertiw ushın <b>/lang</b> buyrıǵın basıń."
        ),
    },
    "uz": {
        "choose_lang": "🌐 Tilni tanlang:",
        "lang_saved": "✅ Til tanlandi: O'zbekcha!\n\nGuruhda yangi o'yin boshlash uchun /durak buyrug'ini yuboring.",
        "open_host": "👑 O'yinni ochish (mezbon)",
        "open_game": "🃏 O'yinni ochish",
        "role_host_dm": "👑 Siz ushbu o'yin mezbonisiz",
        "role_player_dm": "🎮 Siz o'yinga qo'shildingiz",
        "tap_below_dm": "Quyidagi tugmani bosib Telegram ichida stolni oching 👇",
        "not_enabled": "❌ Ushbu chatda /durak buyrug'i yoqilmagan.",
        "create_fail": "❌ O'yin yaratishda xatolik yuz berdi:",
        "game_post": "🃏 <b>Durak o'yini!</b>\n\n🆔 O'yin kodi: <code>{game_id}</code>\n👑 Mezbon: {host}\n\n👇 O'z tugmangizni bosing:",
        "btn_host": "👑 Mezbon (faqat yaratuvchi)",
        "btn_join": "🎮 O'yinchi bo'lib qo'shilish",
        "only_creator": "Bu tugmani faqat o'yinni yaratgan odam bosa oladi.",
        "you_creator": "Siz o'yin yaratuvchisisiz — 👑 Mezbon tugmasini bosing.",
        "check_dm": "Bot bilan shaxsiy chatga (DM) o'ting 📩",
        "joined_chat": "{icon} {name} o'yinga qo'shildi",
        "open_dm_btn": "📩 Botda ochish (DM)",
        "open_dm_msg": "{name}, Telegram ichida o'ynash uchun botni shaxsiy chatda oching 👇",
        "role_host_short": "👑 Mezbon",
        "role_player_short": "🎮 O'yinchi",
        "tap_short": "O'yin kodi: <code>{game_id}</code>\n\nQuyidagi tugmani bosing 👇",
        "welcome_pm": (
            "Salom! Men ko'p o'yinchili <b>Durak</b> o'yini botiman.\n\n"
            "🃏 Guruhga qo'shib, yangi stol ochish uchun <b>/durak</b> buyrug'ini yuboring.\n"
            "🌐 Tilni o'zgartirish uchun <b>/lang</b> buyrug'ini bosing."
        ),
    },
    "ru": {
        "choose_lang": "🌐 Выберите язык:",
        "lang_saved": "✅ Язык выбран: Русский!\n\nОтправьте /durak в группе, чтобы создать новый стол.",
        "open_host": "👑 Открыть игру (хост)",
        "open_game": "🃏 Открыть игру",
        "role_host_dm": "👑 Вы создатель игры",
        "role_player_dm": "🎮 Вы присоединились к игре",
        "tap_below_dm": "Нажмите кнопку ниже, чтобы открыть стол в Telegram 👇",
        "not_enabled": "❌ Команда /durak отключена в этом чате.",
        "create_fail": "❌ Ошибка при создании игры:",
        "game_post": "🃏 <b>Игра в Дурака!</b>\n\n🆔 Код игры: <code>{game_id}</code>\n👑 Хост: {host}\n\n👇 Нажмите свою кнопку:",
        "btn_host": "👑 Хост (только создатель)",
        "btn_join": "🎮 Войти как игрок",
        "only_creator": "Нажать может только создатель игры.",
        "you_creator": "Вы создатель — нажмите 👑 Хост.",
        "check_dm": "Проверьте личные сообщения 📩",
        "joined_chat": "{icon} {name} вошёл в игру",
        "open_dm_btn": "📩 Открыть в ЛС",
        "open_dm_msg": "{name}, откройте бота в личных сообщениях, чтобы играть 👇",
        "role_host_short": "👑 Хост",
        "role_player_short": "🎮 Игрок",
        "tap_short": "Код игры: <code>{game_id}</code>\n\nНажмите ниже 👇",
        "welcome_pm": (
            "Привет! Я бот для сетевой игры в <b>Дурака</b>.\n\n"
            "🃏 Используйте <b>/durak</b> в группе, чтобы создать стол.\n"
            "🌐 Сменить язык: <b>/lang</b>."
        ),
    },
    "en": {
        "choose_lang": "🌐 Choose language:",
        "lang_saved": "✅ Language set to English!\n\nUse /durak in a group to create a new table.",
        "open_host": "👑 Open game (host)",
        "open_game": "🃏 Open game",
        "role_host_dm": "👑 You are the host",
        "role_player_dm": "🎮 You joined",
        "tap_below_dm": "Tap below to open the table inside Telegram 👇",
        "not_enabled": "❌ /durak is not enabled in this chat.",
        "create_fail": "❌ Failed to create game:",
        "game_post": "🃏 <b>Durak game!</b>\n\n🆔 Code: <code>{game_id}</code>\n👑 Host: {host}\n\n👇 Tap your button:",
        "btn_host": "👑 Host (creator only)",
        "btn_join": "🎮 Join as player",
        "only_creator": "Only the creator can press this.",
        "you_creator": "You are the creator — tap 👑 Host.",
        "check_dm": "Check your DM 📩",
        "joined_chat": "{icon} {name} joined the game",
        "open_dm_btn": "📩 Open in DM",
        "open_dm_msg": "{name}, open the bot in DM to play inside Telegram 👇",
        "role_host_short": "👑 Host",
        "role_player_short": "🎮 Player",
        "tap_short": "Game code: <code>{game_id}</code>\n\nTap below 👇",
        "welcome_pm": (
            "Hi! I host the multiplayer <b>Durak</b> game.\n\n"
            "🃏 Use <b>/durak</b> in a group to create a new table.\n"
            "🌐 Change language: <b>/lang</b>."
        ),
    },
}

def _t(ctx: ContextTypes.DEFAULT_TYPE, user_id: int, key: str) -> str:
    lang = ctx.bot_data.get("user_langs", {}).get(user_id, "kaa")
    return TEXTS.get(lang, TEXTS["kaa"])[key]

def _lang_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🇺🇿 Qaraqalpaqsha", callback_data="setlang:kaa"),
            InlineKeyboardButton("🇺🇿 O'zbekcha", callback_data="setlang:uz"),
        ],
        [
            InlineKeyboardButton("🇷🇺 Русский", callback_data="setlang:ru"),
            InlineKeyboardButton("🇬🇧 English", callback_data="setlang:en"),
        ],
    ])

@dataclass
class DurakConfig:
    backend_url: str
    webapp_url: str
    allowed_chat_id: Optional[int] = None

_CONFIG: Optional[DurakConfig] = None

def _cfg() -> DurakConfig:
    if _CONFIG is None:
        raise RuntimeError("Call register_durak_handlers(...) first.")
    return _CONFIG

def _create_game_session() -> str:
    req = urllib.request.Request(
        f"{_cfg().backend_url}/api/create",
        data=json.dumps({}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=5) as r:
        return json.loads(r.read())["game_id"]

def _webapp_kb(ctx: ContextTypes.DEFAULT_TYPE, game_id: str, user_id: int, name: str, is_host: bool) -> InlineKeyboardMarkup:
    url = (
        f"{_cfg().webapp_url}/"
        f"?game_id={game_id}&user_id={user_id}"
        f"&name={urllib.parse.quote(name or 'Player')}"
        f"&host={'1' if is_host else '0'}"
    )
    label = _t(ctx, user_id, "open_host" if is_host else "open_game")
    return InlineKeyboardMarkup([[InlineKeyboardButton(label, web_app=WebAppInfo(url=url))]])

async def _send_webapp_to_user(ctx: ContextTypes.DEFAULT_TYPE, user, game_id: str, is_host: bool) -> bool:
    kb = _webapp_kb(ctx, game_id, user.id, user.first_name or "Player", is_host)
    role = _t(ctx, user.id, "role_host_dm" if is_host else "role_player_dm")
    tap_text = _t(ctx, user.id, "tap_below_dm")
    try:
        await ctx.bot.send_message(
            chat_id=user.id,
            text=f"{role} — <code>{game_id}</code>\n\n{tap_text}",
            parse_mode="HTML",
            reply_markup=kb,
        )
        return True
    except Exception:
        return False

async def cmd_lang(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        TEXTS["kaa"]["choose_lang"],
        reply_markup=_lang_keyboard(),
    )

async def cb_setlang(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    q = update.callback_query
    lang = q.data.split(":", 1)[1]
    if lang not in TEXTS:
        lang = "kaa"
    ctx.bot_data.setdefault("user_langs", {})[q.from_user.id] = lang
    await q.answer()
    await q.message.edit_text(TEXTS[lang]["lang_saved"])

async def cmd_durak(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    cfg = _cfg()
    chat = update.effective_chat
    creator = update.effective_user

    if cfg.allowed_chat_id is not None and chat.id != cfg.allowed_chat_id:
        await update.message.reply_text(_t(ctx, creator.id, "not_enabled"))
        return

    try:
        game_id = _create_game_session()
    except Exception as e:
        await update.message.reply_text(f"{_t(ctx, creator.id, 'create_fail')} {e}")
        return

    ctx.bot_data.setdefault("durak_creators", {})[game_id] = creator.id

    text = _t(ctx, creator.id, "game_post").format(game_id=game_id, host=creator.first_name)
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton(_t(ctx, creator.id, "btn_host"), callback_data=f"durak_host:{game_id}")],
        [InlineKeyboardButton(_t(ctx, creator.id, "btn_join"), callback_data=f"durak_join:{game_id}")],
    ])
    await update.message.reply_text(text, parse_mode="HTML", reply_markup=keyboard)

async def cb_durak(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    cfg = _cfg()
    q = update.callback_query
    user = q.from_user

    if cfg.allowed_chat_id is not None and q.message.chat.id != cfg.allowed_chat_id:
        await q.answer(_t(ctx, user.id, "not_enabled"), show_alert=True)
        return

    data = q.data or ""
    if ":" not in data:
        await q.answer()
        return
    action, game_id = data.split(":", 1)

    creator_id = ctx.bot_data.get("durak_creators", {}).get(game_id)

    if action == "durak_host":
        if user.id != creator_id:
            await q.answer(_t(ctx, user.id, "only_creator"), show_alert=True)
            return
        is_host = True
    else:
        if user.id == creator_id:
            await q.answer(_t(ctx, user.id, "you_creator"), show_alert=True)
            return
        is_host = False

    ok = await _send_webapp_to_user(ctx, user, game_id, is_host)
    if ok:
        await q.answer(_t(ctx, user.id, "check_dm"))
        icon = "👑" if is_host else "🎮"
        await q.message.reply_text(
            _t(ctx, user.id, "joined_chat").format(icon=icon, name=user.first_name)
        )
        return

    bot_me = await ctx.bot.get_me()
    role_code = "h" if is_host else "p"
    deeplink = "https://" + "t.me/" + f"{bot_me.username}?start=durak_{game_id}_{role_code}"
    kb = InlineKeyboardMarkup([[InlineKeyboardButton(_t(ctx, user.id, "open_dm_btn"), url=deeplink)]])
    await q.answer()
    await q.message.reply_text(
        _t(ctx, user.id, "open_dm_msg").format(name=user.first_name),
        reply_markup=kb,
    )

async def cmd_start(update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
    args = ctx.args or []
    user = update.effective_user
    chat = update.effective_chat

    if args and args[0].startswith("durak_"):
        parts = args[0].split("_")
        if len(parts) >= 3:
            game_id = parts[1]
            is_host = parts[2] == "h"
            kb = _webapp_kb(ctx, game_id, user.id, user.first_name or "Player", is_host)
            role = _t(ctx, user.id, "role_host_short" if is_host else "role_player_short")
            tap_msg = _t(ctx, user.id, "tap_short").format(game_id=game_id)
            await update.message.reply_text(
                f"{role} — {tap_msg}",
                parse_mode="HTML",
                reply_markup=kb,
            )
            return

    if chat.type == "private":
        await update.message.reply_text(
            _t(ctx, user.id, "welcome_pm"),
            parse_mode="HTML",
            reply_markup=_lang_keyboard(),
        )

def register_durak_handlers(
    app: Application,
    *,
    backend_url: str,
    webapp_url: str,
    allowed_chat_id: Optional[int] = None,
    register_start: bool = True,
) -> None:
    global _CONFIG
    _CONFIG = DurakConfig(
        backend_url=backend_url.rstrip("/"),
        webapp_url=webapp_url.rstrip("/"),
        allowed_chat_id=allowed_chat_id,
    )

    app.add_handler(CommandHandler("durak", cmd_durak))
    app.add_handler(CommandHandler("lang", cmd_lang))
    app.add_handler(CallbackQueryHandler(cb_setlang, pattern=r"^setlang:"))
    app.add_handler(CallbackQueryHandler(cb_durak, pattern=r"^durak_(host|join):"))
    if register_start:
        app.add_handler(CommandHandler("start", cmd_start))
