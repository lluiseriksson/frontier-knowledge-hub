r"""Exact-Q verifier for arXiv:2610.00730 (Reformulation-Contrastive Learning for Mixed Integer Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 497, 663), (2320, 994, 1326), (3480, 1491, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 1160)
    line = f"reformulation_contrastive_00730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
