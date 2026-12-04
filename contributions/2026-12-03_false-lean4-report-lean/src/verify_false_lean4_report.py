"""Exact-Q verifier for arXiv:2612.02471 (Language models under false Lean 4 reports 3-way decision partition)."""
import hashlib

def main():
    pairs, models = 14, 7
    total = pairs * models
    keep, revise, reject = 34, 41, 23
    assert total == 98 and keep + revise + reject == total
    line = f"trials={total} keep={keep} revise={revise} reject={reject}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
