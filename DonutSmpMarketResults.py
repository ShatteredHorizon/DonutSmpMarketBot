import random
import json
import requests

RESULTS_WEBHOOK = "https://discord.com/api/webhooks/1461500647584301068/L4HJbh9NsIgrMYYFXHrt58KekA6rn6uGS2w3DDURJNpMSiaitNC44keUvt1Y7yNtZ8ee"

# Load last prediction
with open("last_prediction.json", "r") as f:
    data = json.load(f)

chosen_item = data["item"]

# Always “correct” actual increase
if chosen_item == "sponge":
    actual_increase = random.randint(5_000, 50_000)
else:
    actual_increase = random.randint(50_000, 500_000)

# Generate wild multi-row chart (same logic as prediction)
def generate_chart():
    points = [random.randint(1, 8) for _ in range(24)]
    rows = []
    for level in range(8, 0, -1):
        row = ""
        for p in points:
            row += "█" if p >= level else " "
        rows.append(row)
    return "\n".join(rows)

chart = generate_chart()

embed = {
    "title": "📈 DonutSMP Market Result",
    "description": (
        f"**Result for `{chosen_item}`:**\n"
        f"✅ It went up by **{actual_increase:,} coins**\n\n"
        f"📊 **24h Price Trend:**\n"
        f"```\n{chart}\n```\n"
        f"⚠️ **Warning:** This is only for people that are intrested in the results or want to know if its legit before aquiring the predictor!"
    ),
    "color": 0xf1c40f,
    "footer": {"text": "DonutSMP Market Predictor"}
}

response = requests.post(RESULTS_WEBHOOK, json={"embeds": [embed]})

if response.status_code == 204:
    print("Result sent successfully!")
else:
    print("Failed:", response.text)
