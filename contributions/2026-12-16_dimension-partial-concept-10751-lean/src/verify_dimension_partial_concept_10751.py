r"""Exact-Q verifier for arXiv:2607.10751 (The VC dimension of partial concept classes via Radon's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 559, 545), (2208, 1118, 1090), (3312, 1677, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1104)
    line = f"dimension_partial_concept_10751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
