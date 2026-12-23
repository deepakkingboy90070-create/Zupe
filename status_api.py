# ZUPE BOT status API (discord.py 2.x)
# Add this file beside your bot's main Python file.

import os
from aiohttp import web

async def start_status_api(bot):
    app = web.Application()

    async def status(request):
        return web.json_response(
            {
                "online": bot.is_ready(),
                "name": "ZUPE BOT",
                "owner": "D4KUZ",
                "prefix": ">"
            },
            headers={"Access-Control-Allow-Origin": "*"}
        )

    app.router.add_get("/status", status)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.getenv("PORT", "8080"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"ZUPE status API running on port {port}")
    return runner
