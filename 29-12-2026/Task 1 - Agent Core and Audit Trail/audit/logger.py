import json
import re
import uuid
from datetime import datetime, timezone
from pathlib import Path


LOG_FILE = Path("audit/audit.jsonl")


def mask_emails(value):
    text = str(value)

    return re.sub(
        r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}',
        '***@***.com',
        text
    )


class AuditLogger:

    def __init__(self):
        self.run_id = str(uuid.uuid4())
        LOG_FILE.parent.mkdir(exist_ok=True)

    def log_step(
        self,
        step,
        thought,
        action,
        action_input,
        observation,
        tokens
    ):
        record = {
            "run_id": self.run_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "step": step,
            "thought": mask_emails(thought),
            "action": action,
            "action_input": mask_emails(action_input),
            "observation": mask_emails(observation),
            "tokens": tokens
        }

        with open(LOG_FILE, "a", encoding="utf-8") as file:
            file.write(json.dumps(record) + "\n")

        return record