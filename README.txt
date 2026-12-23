ZUPE BOT WEBSITE — READY FOR GITHUB PAGES

CONTENTS
- index.html: complete responsive black/red ZUPE BOT website
- status_api.py: optional live status API module for your discord.py bot

PUBLISH WEBSITE (FREE)
1. Open https://github.com/deepakkingboy90070-create/Zupe
2. Upload index.html to the repository ROOT (same level as README).
3. Commit the file to branch main.
4. Open Settings > Pages.
5. Set Source = Deploy from a branch.
6. Set Branch = main and folder = /(root), then Save.
7. Ensure Custom domain is EMPTY. Remove an unwanted root CNAME file if present.
8. Wait for the Pages deployment in the Actions tab.
9. Visit https://deepakkingboy90070-create.github.io/Zupe/

BOT INVITE
The invite button uses the supplied client ID and requests bot + applications.commands scopes with no permissions preselected. Choose only the permissions your bot actually needs when configuring it.

LIVE STATUS (OPTIONAL)
GitHub Pages cannot run Python or host the Discord bot. The website is ready to display live status, but a public status API must run on the SAME hosting provider as your bot.

For discord.py:
1. Upload status_api.py into your existing bot project.
2. In your main bot file, add:
       import asyncio
       from status_api import start_status_api
3. In your existing on_ready event, do NOT start a new API server every time the bot reconnects. Prefer starting it once during bot startup, before bot.run(), by using an async setup hook if your bot architecture supports it. If using commands.Bot, one pattern is:
       async def setup_hook():
           bot.status_runner = await start_status_api(bot)
       bot.setup_hook = setup_hook
   Keep your existing setup_hook contents if you already have one; merge the call into it.
4. Your hosting must expose the assigned HTTP port through the PORT environment variable and provide a public URL for that service.
5. Open index.html and set:
       const STATUS_API = "https://YOUR-ACTUAL-BOT-HOST/status";
   Replace the example with the actual public endpoint from your hosting provider.
6. Commit the updated index.html to GitHub Pages.

Until STATUS_API is set and reachable, the page deliberately shows STATUS NOT CONFIGURED instead of pretending the bot is online.

NOTES
- Example commands on the page are illustrative; edit them to match commands your bot really supports.
- Keep the existing bot token private. Never put a Discord bot token in index.html or any public GitHub file.
- This website does not replace your Discord bot hosting. GitHub Pages only hosts the static website.
