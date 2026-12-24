# Don't Remove Credit @VJ_Bots
# Subscribe YouTube Channel For Amazing Bot @Tech_VJ
# Ask Doubt on telegram @KingVJ01

# Every text below is HTML (the bot's default parse mode). Keep the {} / {name} placeholders as they are:
# the code fills them in. Texts shown as a photo caption must stay under 1024 characters.
# Pop-up alerts (ALRT_TXT, OLD_ALRT_TXT, TOP_ALRT_MSG, MVE_NT_FND) are plain text: Telegram shows no HTML there.

class script(object):
    START_TXT = """<b>🎬 Welcome to CINEMAX MOVIE FILTER, {}!</b>

Your movie &amp; series search assistant.

<blockquote>🔎 Search a movie or series by its title
📂 Find matching files from the connected library
⚡ Clear results with available details</blockquote>

<b>➕ Add me to your group</b> to let members search the library.

<i>Use /help to learn how to search.</i>"""

    CLONE_START_TXT = """<b>👋 Hey {}!</b>

I'm <a href='https://t.me/{}'>{}</a> 🤖

<blockquote>🔎 Send me the name of a movie or series and I'll search for it.</blockquote>"""

    ABOUT_TXT = """<b>🎬 About CINEMAX MOVIE FILTER</b>

<blockquote>🏷 <b>Bot</b> ›  <a href='https://t.me/{}'>{}</a>
👨‍💻 <b>Project</b> ›  <a href='{}'>CINEMAX GitHub</a>
🔎 <b>Purpose</b> ›  Search the connected media library
🗄 <b>Database</b> ›  MongoDB
🐍 <b>Language</b> ›  Python</blockquote>

<i>Only files you are authorized to share should be stored and distributed.</i>"""

    CLONE_ABOUT_TXT = """<b>🤖 About this bot</b>

<blockquote>🏷 <b>Name</b> ›  {}
💞 <b>Best friend</b> ›  <a href='tg://settings'>this person</a>
🧬 <b>Cloned from</b> ›  <a href='https://t.me/{}'>{}</a>
📚 <b>Library</b> ›  <a href='https://github.com/kurigram-org/kurigram'>Kurigram</a>
🐍 <b>Language</b> ›  <a href='https://www.python.org/'>Python 3</a>
🗄 <b>Database</b> ›  <a href='https://www.mongodb.com/'>MongoDB</a>
🏷 <b>Version</b> ›  v2.7.1 (stable)</blockquote>"""

    CLONE_TXT = """<b>🧬 Clone Mode</b>

Make your very own copy of this bot with /clone

<blockquote>📣 Broadcast to the users of your clone
📂 Millions of files already indexed, nothing to add
⚡ Ready in under a minute</blockquote>"""

    REFERRAL_TXT = """<b>🎁 REFER &amp; EARN</b>

Invite friends and get <b>{reward}</b> of premium, free 💎

<b>🔗 Your link</b>
<code>{link}</code>

<b>📊 Progress</b>
<blockquote>{bar}  {done}/{total}</blockquote>
<i>Only new users who start the bot with your link are counted.</i>"""

    VERIFY_TXT = """<b>🔐 VERIFICATION NEEDED</b>

Hey <b>{user}</b>, verify once to unlock your files 🔓

<blockquote>⏳ Valid for <b>{time}</b></blockquote>"""

    VERIFIED_TXT = """<b>✅ VERIFIED</b>

Hey <b>{user}</b>, you're all set 🎉

<blockquote>⏳ Access for the next <b>{time}</b></blockquote>"""

    MYPLAN_TXT = """<b>💎 YOUR PREMIUM</b>

<blockquote>⏳ <b>Time left</b> ›  {left}
📅 <b>Expires</b> ›  {expiry}</blockquote>"""

    NOPLAN_TXT = """<b>💤 NO ACTIVE PREMIUM</b>

Go premium for no verification, no ads and instant files ⚡

Pick an option below 👇"""

    TRIAL_TXT = """<b>🎉 TRIAL STARTED</b>

<blockquote>💎 Premium is on for <b>5 minutes</b>. Enjoy!</blockquote>"""

    TRIAL_USED_TXT = """<b>⚠️ Trial already used</b>

Tap below to see the premium plans 💎"""

    LOG_TEXT_G = """<b>#NewGroup</b> 🆕

<blockquote>👥 <b>Group</b> ›  {}  (<code>{}</code>)
👤 <b>Members</b> ›  <code>{}</code>
➕ <b>Added by</b> ›  {}</blockquote>"""

    LOG_TEXT_P = """<b>#NewUser</b> 🙋

<blockquote>🆔 <b>ID</b> ›  <code>{}</code>
👤 <b>Name</b> ›  {}</blockquote>"""

    ALRT_TXT = """🚫 Hi {}, this isn't your request. Send your own!"""

    OLD_ALRT_TXT = """⌛ Hi {}, this message is too old. Please send your request again."""

    CUDNT_FND = """😕 I couldn't find anything for {}.
Did you mean one of these? 👇"""

    I_CUDNT = """<b>😕 No files found for</b> <i>{}</i>

<blockquote>✅ Check the spelling on Google, then try again</blockquote>

<b>🎬 Movies</b>
<code>Uncharted</code> · <code>Uncharted 2022</code> · <code>Uncharted En</code>

<b>📺 Series</b>
<code>Loki S01</code> · <code>Loki S01E04</code> · <code>Lucifer S03E24</code>

<i>🚫 Avoid symbols such as ' : ( ! , . / )</i>"""

    MVE_NT_FND = """😕 That movie isn't in the database."""

    TOP_ALRT_MSG = """🔎 Searching the database..."""

    MELCOW_ENG = """<b>👋 Hi {}, welcome to {}!</b> 🎉"""

    SHORTLINK_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    REQINFO = """🗑 This message is deleted after 5 minutes. If you don't see your file, check the next page ➡️"""

    SELECT = """🎯 Choose your language, quality, season and episode."""

    SINFO = """📢 Join the channel first, then tap <b>Try again</b>."""

    NORSLTS = """<b>#NoResults</b> ❌

<blockquote>🆔 <b>ID</b> ›  <code>{}</code>
👤 <b>Name</b> ›  {}
💬 <b>Message</b> ›  {}</blockquote>"""

    CAPTION = """<b>📁 {file_name}</b>
💾 <code>{file_size}</code>"""

    TMDB_TEMPLATE_TXT = """<b>🔎 Results for {qurey}</b>

<b>🎬 <a href='{url}'>{title}</a></b> <i>({year})</i>

<blockquote>⭐ <b>Rating</b> ›  {rating} / 10  ({votes} votes)
🎭 <b>Genres</b> ›  {genres}
🗣 <b>Languages</b> ›  <code>{languages}</code>
⏱ <b>Runtime</b> ›  {runtime} min
📅 <b>Released</b> ›  {release_date}
🌍 <b>Countries</b> ›  <code>{countries}</code></blockquote>

⚡ <i>Found in {remaining_seconds}s  ·  Requested by {message.from_user.mention}</i>"""

    PROGRESS_BAR = """\n
<b>✏️ Renaming your file...</b>
<blockquote>🗂 <b>Size</b> ›  {1} | {2}
⏳ <b>Done</b> ›  {0}%
🚀 <b>Speed</b> ›  {3}/s
⏱ <b>Left</b> ›  {4}</blockquote>"""

    RESTART_TXT = """<b>🔄 Bot Restarted!</b>

<blockquote>📅 <b>Date</b> ›  <code>{}</code>
⏰ <b>Time</b> ›  <code>{}</code>
🌐 <b>Timezone</b> ›  <code>Asia/Kolkata</code>
🛠 <b>Build</b> ›  <code>v2.7.1 [ Stable ]</code></blockquote>"""

    LOGO = """
████████╗███████╗███████╗██╗  ██╗    ╔██        ██╗       ██╗
╚═ ██╔══╝██╔════╝██╔════╝██║  ██║     ║██      ██║        ██║
   ██║    █████╗  ██║      ███████║      ║██    ██║         ██║
   ██║    ██╔══╝  ██║      ██╔══██║       ║██  ██║  ╔██     ██║
   ██║    ███████╗███████╗██║  ██║        ║████║   ║████████║
   ╚═╝    ╚══════╝╚══════╝╚═╝  ╚═╝        ╚════╝   ╚════════╝"""

    ENGLISH_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    TAMIL_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    HINDI_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    TELUGU_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    MALAYALAM_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    GUJARATI_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    KANNADA_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    BANGLADESH_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""

    URDU_INFO = """<b>🎬 CINEMAX Movie Library</b>

This bot helps you search the connected media library.

<i>Use /help for instructions. Monetized shortlinks and earning features are disabled.</i>"""
