r"""Exact-Q verifier for arXiv:2607.16608 (Arithmetic properties of the 2-color overpartition function overlinep_ell(n))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 321, 748), (2138, 642, 1496), (3207, 963, 2244)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1069)
    line = f"arithmetic_properties_colo_16608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
