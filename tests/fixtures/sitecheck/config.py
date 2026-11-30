import os


def load_config():
    """Read the settings from the environment."""
    return {
        "targets": [t for t in os.environ.get("SITECHECK_TARGETS", "").split(",") if t],
        "interval": int(os.environ.get("SITECHECK_INTERVAL", "300")),
        "timeout": int(os.environ.get("SITECHECK_TIMEOUT", "10")),
        "webhook": os.environ.get("SLACK_WEBHOOK_URL", ""),
        "port": int(os.environ.get("PORT", "8080")),
    }
