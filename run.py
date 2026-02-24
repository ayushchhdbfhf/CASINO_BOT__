from highrise.__main__ import main

from importlib import import_module

from riggedfork3 import BotDefinition

import asyncio

BOT_FILE = "riggedfork3"

BOT_CLASS = "BlackjackBot"

ROOM_ID = "6984244ea07f5aad4704add1"

API_TOKEN = "140b6e8a089ab7785ec154d26d52708b2ab6d7464cfa81a68da48053b5f6bff2"

def start():

    bot_class = getattr(import_module(BOT_FILE), BOT_CLASS)

    bot = BotDefinition(bot_class(), ROOM_ID, API_TOKEN)

    asyncio.run(main([bot]))

if __name__ == "__main__":

    start()
