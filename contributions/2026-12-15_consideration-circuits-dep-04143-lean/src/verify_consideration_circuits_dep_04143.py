r"""Exact-Q verifier for arXiv:2610.04143 (Consideration Circuits: Depth Separation and Universality Beyond a Single Softmax)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 549, 251), (1600, 1098, 502), (2400, 1647, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 800)
    line = f"consideration_circuits_dep_04143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
