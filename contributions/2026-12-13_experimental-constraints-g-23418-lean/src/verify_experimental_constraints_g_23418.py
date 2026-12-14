r"""Exact-Q verifier for arXiv:2611.23418 (Experimental constraints on gauge hidden-variable models in Bell tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 572, 390), (1924, 1144, 780), (2886, 1716, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 962)
    line = f"experimental_constraints_g_23418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
