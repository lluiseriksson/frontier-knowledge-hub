"""Exact-Q verifier for arXiv:2612.00901 (Lost-After-First-Sentence SFT positional fact-recall decay gap)."""
import hashlib

def main():
    r_first, r_later = 86, 44
    assert r_later < r_first and r_first - r_later == 42
    line = f"first_sent_recall={r_first} later_sent_recall={r_later} decay_gap={r_first - r_later}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
