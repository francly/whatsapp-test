import urllib.request, json

GATEWAY = "http://127.0.0.1:3000"
CHAT_ID = "60162636886@s.whatsapp.net"
MSG = "TEST: WhatsApp bridge check"

payload = {"chatId": CHAT_ID, "message": MSG}
req = urllib.request.Request(
    f"{GATEWAY}/send",
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json"},
    method="POST"
)
with urllib.request.urlopen(req, timeout=15) as resp:
    result = json.loads(resp.read())
    print("RESULT:", result)
    assert result.get("success") == True, f"SEND FAILED: {result}"
print("TEST PASSED")
