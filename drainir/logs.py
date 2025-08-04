import logging
logging.basicConfig(level=logging.INFO, format='[%(asctime)s] [%(levelname)s] %(message)s')

logging.getLogger('urllib3').setLevel(logging.WARNING)
logging.getLogger('aiohttp').setLevel(logging.WARNING)

def info(text):
    logging.info(text)
def warning(text):
    logging.warning(text)
def error(text):
    logging.error(text)