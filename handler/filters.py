import re

def check_phone(phone: str) -> bool:
    if not isinstance(phone, str):
        return False
    normalized = re.sub(r"[ \-()]", "", phone)
    pattern = r"^\+998\d{9}$"
    return bool(re.match(pattern, normalized))

def check_location(latitude, longitude):
    if isinstance(latitude, (int, float)) and isinstance(longitude, (int, float)):
        if -90 <= latitude <= 90 and -180 <= longitude <= 180:
            return True
    return False