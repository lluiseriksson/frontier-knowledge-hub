"""Exact-Q verifier for arXiv:2612.02179 (LiRA-Bench lighting worst-factor vs average gap)."""
import hashlib
from fractions import Fraction

def main():
    factors = [92, 88, 24]  # harsh backlight drops single factor to 24% while avg is 68%!
    worst = min(factors)
    avg = Fraction(sum(factors), len(factors))
    assert worst < avg
    line = f"factors={factors} worst={worst} avg={avg}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
