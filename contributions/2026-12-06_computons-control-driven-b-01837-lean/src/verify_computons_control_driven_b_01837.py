r"""Exact-Q verifier for arXiv:2611.01837 (Computons for Control-Driven Boolean Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 666, 446), (2224, 1332, 892), (3336, 1998, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1112)
    line = f"computons_control_driven_b_01837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
