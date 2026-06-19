from datetime import datetime, timezone

import boto3
from botocore.exceptions import BotoCoreError, ClientError

from config import AWS_REGION

RUNNING_STATE = "running"


def _timestamp():
    return datetime.now(timezone.utc).isoformat()


def _result(instance_id, state, public_ip=None, error=None):
    if error:
        return {
            "monitor_type": "aws",
            "check_name": "ec2",
            "target": instance_id,
            "status": "DOWN",
            "value": None,
            "message": error,
            "timestamp": _timestamp(),
        }

    is_up = state == RUNNING_STATE
    ip_note = f", ip={public_ip}" if public_ip else ""
    return {
        "monitor_type": "aws",
        "check_name": "ec2",
        "target": instance_id,
        "status": "UP" if is_up else "DOWN",
        "value": None,
        "message": f"{state}{ip_note}",
        "timestamp": _timestamp(),
    }


def check_instance(instance):
    instance_id = instance["InstanceId"]
    state = instance["State"]["Name"]
    public_ip = instance.get("PublicIpAddress")
    return _result(instance_id, state, public_ip)


def run_all():
    try:
        client_kwargs = {}
        if AWS_REGION:
            client_kwargs["region_name"] = AWS_REGION
        ec2 = boto3.client("ec2", **client_kwargs)
        response = ec2.describe_instances()
    except (BotoCoreError, ClientError) as exc:
        return [
            {
                "monitor_type": "aws",
                "check_name": "ec2",
                "target": "aws",
                "status": "DOWN",
                "value": None,
                "message": str(exc),
                "timestamp": _timestamp(),
            }
        ]

    results = []
    for reservation in response.get("Reservations", []):
        for instance in reservation.get("Instances", []):
            results.append(check_instance(instance))

    if not results:
        return [
            {
                "monitor_type": "aws",
                "check_name": "ec2",
                "target": "aws",
                "status": "UP",
                "value": None,
                "message": "No EC2 instances in this region",
                "timestamp": _timestamp(),
            }
        ]

    return results


if __name__ == "__main__":
    for result in run_all():
        print(result)
