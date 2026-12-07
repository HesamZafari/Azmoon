import os
import re
import sys
from getpass import getpass
from urllib.parse import urlsplit


class GapGPTError(Exception):
    pass


def generate(prompt):
    try:
        from openai import APIConnectionError, APIStatusError, APITimeoutError, DefaultHttpxClient, OpenAI
    except ModuleNotFoundError:
        raise GapGPTError("ابتدا python -m pip install -r practice-studio/requirements.txt را اجرا کنید.") from None

    base = os.environ.get("GAPGPT_BASE_URL", "https://api.gapgpt.ir/v1").strip()
    model = os.environ.get("GAPGPT_MODEL", "gapgpt-deepseek-v4.1-flash").strip()
    key = os.environ.get("GAPGPT_API_KEY", "").strip()
    if not re.fullmatch(r"[!-~]+", key) and sys.stdin.isatty():
        try:
            key = getpass("Paste your GapGPT API key (hidden): ").strip()
        except (EOFError, KeyboardInterrupt):
            raise GapGPTError("ورود کلید لغو شد.") from None
    if not key or not re.fullmatch(r"[!-~]+", key):
        raise GapGPTError("GAPGPT_API_KEY باید فقط مقدار کلید GapGPT را داشته باشد.")
    parsed = urlsplit(base)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise GapGPTError("نشانی پایهٔ HTTPS را از پنل GapGPT وارد کنید.")

    options = {"reasoning": {"effort": "none"}} if model == "gapgpt-deepseek-v4.1-flash" else {}
    print(f"Sending to GapGPT ({model}). Waiting up to 60 seconds for a response…",
          file=sys.stderr, flush=True)
    try:
        with OpenAI(api_key=key, base_url=base, timeout=60, max_retries=0,
                    http_client=DefaultHttpxClient(follow_redirects=False)) as client:
            response = client.responses.create(model=model, input=prompt, **options)
            reply = response.output_text.strip()
    except APIStatusError as error:
        request_id = error.response.headers.get("x-request-id", "")
        trace = ""
        if re.fullmatch(r"[a-zA-Z0-9_-]{1,100}", request_id) and key not in request_id:
            trace = f" شناسهٔ درخواست: {request_id}"
        raise GapGPTError(f"GapGPT در مسیر /responses خطای HTTP {error.status_code} داد.{trace}") from None
    except APITimeoutError:
        raise GapGPTError(f"زمان انتظار پاسخ از {parsed.hostname} تمام شد.") from None
    except APIConnectionError as error:
        cause = type(error.__cause__).__name__
        raise GapGPTError(f"ارتباط با {parsed.hostname} کامل نشد ({cause}).") from None
    except (ValueError, AttributeError, TypeError):
        raise GapGPTError("قالب پاسخ GapGPT با Responses API سازگار نبود.") from None
    if not reply:
        raise GapGPTError("GapGPT پاسخ متنی برنگرداند.")
    return reply
