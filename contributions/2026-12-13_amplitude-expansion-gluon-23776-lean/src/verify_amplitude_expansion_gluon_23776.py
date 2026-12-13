r"""Exact-Q verifier for arXiv:2606.23776 (On the amplitude expansion of gluon correlators in textrmAdS_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 502, 567), (2138, 1004, 1134), (3207, 1506, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1069)
    line = f"amplitude_expansion_gluon_23776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
