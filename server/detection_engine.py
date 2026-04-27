def analyze(log):
    if log.get("alert"):
        return {
            "status": "ALERT",
            "message": f"Suspicious activity detected: {log}"
        }
    return {"status": "OK"}