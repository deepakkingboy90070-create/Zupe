"""
Optional live-status API for a discord.py bot.
Copy this file into your bot project and follow README.txt.
Requires aiohttp (already commonly installed with discord.py).
"""
import os
from aiohttp import web

def make_status_app(bot):
    async def status(request):
        response = web.json_response({"online": bool(bot.is_ready())})
        response.headers["Access-Control-Allow-Origin"] = "*"
        response.headers["Cache-Control"] = "no-store"
        return response

    app = web.Application()
    app.router.add_get("/status", status)
    return app

async def start_status_api(bot):
    app = make_status_app(bot)
    runner = web.AppRunner(app)
    await runner.setup()
    port = int(os.environ.get("PORT", "8080"))
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"ZUPE status API listening on port {port}")
    return runner
