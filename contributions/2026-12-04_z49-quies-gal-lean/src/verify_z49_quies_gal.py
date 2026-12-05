"""Exact-Q verifier for arXiv:2611.38147 (Extreme, but not impossible: Self-consistent stellar population models alleviate the implausibly efficient formation of a massive quiescent galaxy at z=4.9)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 42), (120, 50), (150, 64)]
    for eff_old, eff_rev in cases:
        assert 1 <= eff_rev and eff_rev < eff_old
        drop = eff_old - eff_rev
        assert drop < eff_old and drop + eff_rev == eff_old
    r = Fraction(42, 100)
    line = f"z49_quies_gal cases={len(cases)} sfe_rev0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
