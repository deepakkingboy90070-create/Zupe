ZUPE BOT — PREMIUM WEBSITE FILES

FILES
- index.html: Complete responsive black/red premium website.
- status_api.py: Optional live status endpoint for a discord.py bot.
- requirements-status.txt: Dependency for the status endpoint.

GITHUB PAGES SETUP
1. Download and extract this ZIP.
2. Open your GitHub repository: deepakkingboy90070-create/Zupe
3. Upload index.html to the repository ROOT (not inside another folder).
4. Commit the upload.
5. Open Settings > Pages.
6. Set Source to "Deploy from a branch", branch "main", folder "/ (root)".
7. Save and wait for the Pages deployment to finish.
8. Website URL: https://deepakkingboy90070-create.github.io/Zupe/

BOT STATUS
The website layout is ready, but GitHub Pages cannot run a Discord bot or Python API.
Until STATUS_API in index.html is set to your public status endpoint, the page displays
"NOT CONFIGURED".

For a discord.py 2.x bot:
1. Upload status_api.py beside your bot's main Python file.
2. Add `from status_api import start_status_api` near the imports.
3. In your existing bot's on_ready event, add:

   if not getattr(bot, "status_runner", None):
       bot.status_runner = await start_status_api(bot)

   Replace `bot` with your actual bot variable name if it is different.
   If your on_ready function is not async, do not paste this there; send your
   main bot file so the integration can be done correctly.
4. Add aiohttp to requirements.txt (or use requirements-status.txt).
5. Your hosting must expose the assigned PORT and provide a public HTTPS URL.
6. In index.html, change:
   const STATUS_API = "";
   to:
   const STATUS_API = "https://YOUR-PUBLIC-HOST/status";

IMPORTANT
- The feature cards and sample commands are website display content; they do not
  automatically install commands or features into your Discord bot.
- The website invite link uses the supplied bot client ID.
- Review bot permissions in Discord's Developer Portal before inviting the bot.
