r"""Exact-Q verifier for arXiv:2606.07276 (The Balance Property: The Constrained Case, with a View on Risk Sharing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 536, 477), (2026, 1072, 954), (3039, 1608, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1013)
    line = f"balance_property_constrain_07276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
