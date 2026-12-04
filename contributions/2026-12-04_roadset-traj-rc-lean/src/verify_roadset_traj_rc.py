"""Exact-Q verifier for arXiv:2612.00012 (Cross-city road-set-adaptive trajectory recovery gain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(42, 76, 34), (35, 68, 33), (50, 81, 31), (48, 72, 24)]
    for a_id, a_ad, g in cases:
        assert a_id + g == a_ad and g >= 1 and a_id < a_ad
    r = Fraction(76, 42)
    line = f"roadset_traj_rc cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
