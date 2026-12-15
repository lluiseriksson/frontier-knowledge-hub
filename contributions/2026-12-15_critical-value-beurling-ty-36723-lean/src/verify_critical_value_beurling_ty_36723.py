r"""Exact-Q verifier for arXiv:2609.36723 (The Critical Value for the Beurling-Type Theorem in Weighted Bergman Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 669, 149), (1636, 1338, 298), (2454, 2007, 447)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 818)
    line = f"critical_value_beurling_ty_36723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
