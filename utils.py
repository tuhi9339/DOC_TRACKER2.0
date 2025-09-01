import re, random, string, os
from datetime import datetime

def normalize_phone(phone: str, for_chatflow: bool = True) -> str:
    # Remove all non-digit characters
    digits = re.sub(r"\D+", "", phone or "")
    
    # If number starts with 0 and has 11 or 12 digits, strip leading zeros
    if digits.startswith("0") and len(digits) in (11, 12):
        digits = digits.lstrip("0")
    
    # Just keep the 15-digit case, but DO NOT prepend 91 anymore
    if for_chatflow and (len(digits) == 15):
        digits = digits  # unchanged
    
    return digits

def gen_tracking_id() -> str:
    stamp = datetime.utcnow().strftime("%Y%m%d%H%M%S")
    rand = "".join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return f"TRK{stamp}{rand}"

def allowed_file(filename: str, allowed):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)