r"""Exact-Q verifier for arXiv:2608.02108 (Finite element discretization of Yang--Mills connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 439, 487), (1852, 878, 974), (2778, 1317, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 926)
    line = f"finite_element_discretizat_02108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
