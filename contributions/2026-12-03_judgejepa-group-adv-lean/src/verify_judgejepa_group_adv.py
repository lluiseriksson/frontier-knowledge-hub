"""Exact-Q verifier for arXiv:2612.04116 (JudgeJEPA group-relative advantage normalization)."""
import hashlib
from fractions import Fraction

def main():
    rs = [Fraction(2, 1), Fraction(5, 1), Fraction(8, 1)]
    mu = sum(rs) / len(rs)
    adv = [r - mu for r in rs]
    assert sum(adv) == 0
    # Shift invariance
    c = Fraction(17, 3)
    rs2 = [r + c for r in rs]
    mu2 = sum(rs2) / len(rs2)
    adv2 = [r - mu2 for r in rs2]
    assert adv2 == adv
    line = f"mu={mu} adv={adv} sum_adv=0 shift_invar=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
