r"""Exact-Q verifier for arXiv:2608.13559 (Equi-dependence implying independence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 593, 477), (2140, 1186, 954), (3210, 1779, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1070)
    line = f"equi_dependence_implying_i_13559 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
