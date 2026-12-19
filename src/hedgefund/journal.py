"""Paper journal. Appends tickets to var/journal.csv. Never touches an exchange."""
import csv, os, sys, time
PATH = os.path.join(os.path.dirname(__file__), "..", "..", "var", "journal.csv")

def log(coin, side, entry, stop, note=""):
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    new = not os.path.exists(PATH)
    with open(PATH, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["time_utc", "coin", "side", "entry", "stop", "note", "mode"])
        w.writerow([time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()), coin, side, entry, stop, note, "paper"])

if __name__ == "__main__":
    log(*sys.argv[1:6])
    print("paper ticket written to", os.path.abspath(PATH))
