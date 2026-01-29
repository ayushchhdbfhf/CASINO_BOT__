from highrise.__main__ import main

from importlib import import_module

from riggedfork3 import BotDefinition

import asyncio

BOT_FILE = "riggedfork3"

BOT_CLASS = "BlackjackBot"

ROOM_ID = "663da7935f9d75c3f42bf455"

API_TOKEN = "a01755ec78266a5363c15cdf1ae98cbbf539ea12e7916b0ed1353ebba80def94"

def start():

    bot_class = getattr(import_module(BOT_FILE), BOT_CLASS)

    bot = BotDefinition(bot_class(), ROOM_ID, API_TOKEN)

    asyncio.run(main([bot]))

if __name__ == "__main__":

    start()