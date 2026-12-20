"""Wi-Fi Backup Plan: one sentence for the great router outage."""
import os

# Civilisation survives on snacks, gossip, and somebody's old guitar.
START = "When the Wi-Fi dies, we declare the kitchen a lighthouse,"
PLAN = "trade memes by shouting them across the sofa,"
END = "and crown whoever remembers a phone number from memory."

def build_wifi_plan():
    """Join the outage plan into a single sentence."""
    return " ".join((START, PLAN, END))


def deliver_wifi_plan():
    """Save the sentence as the bounty entry."""
    line = build_wifi_plan()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")
    print(line)


if __name__ == "__main__":
    deliver_wifi_plan()
# Final note: router blinking red counts as mood lighting now.
