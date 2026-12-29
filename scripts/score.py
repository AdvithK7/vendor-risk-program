import csv
from datetime import date
from pathlib import Path

register = Path(__file__).parent.parent / "05-risk-register" / "register.csv"

def rating(score):
    if score >= 15:
        return "High"
    return "Medium" if score >= 8 else "Low"

with register.open(newline="") as f:
    for r in csv.DictReader(f):
        inherent = int(r["inherent_l"]) * int(r["inherent_i"])
        residual = int(r["residual_l"]) * int(r["residual_i"])
        overdue = r["status"] == "Open" and date.fromisoformat(r["due"]) < date.today()
        flag = " OVERDUE" if overdue else ""
        print(f'{r["id"]}: inherent {inherent}, residual {residual} ({rating(residual)}){flag}')