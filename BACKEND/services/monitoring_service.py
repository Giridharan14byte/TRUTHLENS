import logging
import datetime

logging.basicConfig(
    filename="logs/truthlens.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

def log_event(event: str, payload=None):
    logging.info({
        "event": event,
        "payload": payload,
        "timestamp": str(datetime.datetime.utcnow())
    })
