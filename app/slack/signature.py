import time
import hmac
import hashlib
from fastapi import Request, HTTPException
from app.config.settings import SLACK_SIGNING_SECRET


def verify_slack_signature(request: Request, body: bytes):
    try:
        timestamp = request.headers.get("X-Slack-Request-Timestamp")
        slack_signature = request.headers.get("X-Slack-Signature")

        if not timestamp or not slack_signature:
            raise HTTPException(status_code=400, detail="Missing Slack headers")

        # Replay attack protection
        if abs(time.time() - int(timestamp)) > 60 * 5:
            raise HTTPException(status_code=400, detail="Invalid timestamp")

        basestring = f"v0:{timestamp}:{body.decode()}"

        my_signature = (
            "v0="
            + hmac.new(
                SLACK_SIGNING_SECRET.encode(),
                basestring.encode(),
                hashlib.sha256,
            ).hexdigest()
        )

        if not hmac.compare_digest(my_signature, slack_signature):
            raise HTTPException(status_code=403, detail="Invalid Slack signature")

    except HTTPException:
        # re-raise known errors
        raise

    except Exception as e:
        # unexpected failure
        print("Signature verification error:", str(e))
        raise HTTPException(status_code=500, detail="Internal signature verification error")