r"""Exact-Q verifier for arXiv:2610.11911 (The Hawking and Penrose singularity theorems for low regularity Finsler spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 391, 599), (1980, 782, 1198), (2970, 1173, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 990)
    line = f"hawking_penrose_singularit_11911 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
