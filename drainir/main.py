import asyncio
import threading
import signal
import sys

import config
from database import init_db
import logs

def main():
    logs.info("Инициализируем базу данных...")
    asyncio.run(init_db())
    logs.info("База данных инициализирована!")

    logs.info("Инициализируем ботов...")

    threads = []
    stop_event = threading.Event()

    def signal_handler(sig, frame):
        stop_event.set()
        for thread in threads:
            thread.join(timeout=1)
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)

    for bot in config.bots:
        def bot_wrapper():
            loop = asyncio.new_event_loop()
            asyncio.set_event_loop(loop)
            bot.main()

        thread = threading.Thread(target=bot_wrapper, daemon=True)
        thread.start()
        threads.append(thread)

    while not stop_event.is_set():
        try:
            for thread in threads:
                if thread.is_alive():
                    thread.join(0.1)
        except KeyboardInterrupt:
            stop_event.set()
    
main()