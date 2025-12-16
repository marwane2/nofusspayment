import requests
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response

@api_view(["POST"])
def redeem_code(request):
    code = request.data.get("code")
    if not code:
        return Response({"error": "Code required"}, status=400)

    headers = {
        "Authorization": f"Bearer {settings.REWARBLE_API_TOKEN}",
        "Content-Type": "application/json",
    }

    r = requests.post(
        "https://api.rewarble.com/client/1.00/redeem",
        json={"voucher": code},
        headers=headers,
        timeout=10
    )

    data = r.json()

    if r.status_code != 200 or data.get("redeemed"):
        return Response({"error": "Invalid or already redeemed"}, status=400)

    if data.get("value") != 20:
        return Response({"error": "Only $20 cards allowed"}, status=400)

    return Response({
        "success": True,
        "telegram": settings.TELEGRAM_LINK
    })
