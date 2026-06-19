from datetime import datetime, timezone

from ping3 import ping

from config import PING_HOSTS


def check_host(host):
    response = ping(host)

    if response:
        return {
            "monitor_type": "network",
            "check_name": "ping",
            "target": host,
            "status": "UP",
            "value": round(response * 1000, 2),
            "message": "OK",
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }

    return {
        "monitor_type": "network",
        "check_name": "ping",
        "target": host,
        "status": "DOWN",
        "value": None,
        "message": "No response",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


def run_all():
    return [check_host(host) for host in PING_HOSTS]


if __name__ == "__main__":
    for result in run_all():
        print(result)
