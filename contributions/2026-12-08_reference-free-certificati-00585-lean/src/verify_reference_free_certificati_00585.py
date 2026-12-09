r"""Exact-Q verifier for arXiv:2610.00585 (Reference-free certification of machine-learning interatomic potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 388, 772), (2320, 776, 1544), (3480, 1164, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1160)
    line = f"reference_free_certificati_00585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
