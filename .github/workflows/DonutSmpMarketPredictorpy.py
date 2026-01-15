import random
import json
import requests

PREDICTOR_WEBHOOK = "https://discord.com/api/webhooks/1461498454793654569/OvaXGwyK4eXuTEac63SRkZX_yev0FFbPsMytpl91g2HjivM5cV4YjVj0yNemsgrhmaMn"

items = [
    "ancient debris",
    "deepslate emerald ore",
    "elytra",
    "enchanted golden apple",
    "gilded blackstone",
    "netherite ingot",
    "sponge",
    "skeleton spawner"
]

chosen_item = random.choice(items)

# Prediction logic
if chosen_item == "sponge":
    predicted_increase = random.randint(5_000, 50_000)
else:
    predicted_increase = random.randint(50_000, 500_000)

# Generate a “wild, tall” price chart (8 rows x 24 points)
def generate_chart():
    points = [random.randint(1, 8) for _ in range(24)]
    # create multi-row chart from top (8) to bottom (1)
    rows = []
    for level in range(8, 0, -1):
        row = ""
        for p in points:
            row += "█" if p >= level else " "
        rows.append(row)
    return "\n".join(rows)

chart = generate_chart()

thoughts = [
    "Market sentiment indicates",
    "Analyst prediction says",
    "Recent trades hint that",
    "Data suggests",
    "Price analysis shows"
]

embed = {
    "title": "📊 DonutSMP Market Prediction",
    "description": (
        f"**{random.choice(thoughts)} `{chosen_item}` is trending!**\n\n"
        f"💰 **Expected Increase:** `{predicted_increase:,}` coins\n\n"
        f"📈 **24h Price Trend:**\n"
        f"```\n{chart}\n```\n"
        f"🧠 **Recommendation:** Invest now before the price peaks."
    ),
    "color": 0x1abc9c,
    "footer": {"text": "DonutSMP Market Intelligence™"}
}

response = requests.post(PREDICTOR_WEBHOOK, json={"embeds": [embed]})

if response.status_code == 204:
    print("Prediction sent successfully!")
else:
    print("Failed:", response.text)

# Save prediction for results
with open("last_prediction.json", "w") as f:
    json.dump({"item": chosen_item, "predicted_increase": predicted_increase}, f)
