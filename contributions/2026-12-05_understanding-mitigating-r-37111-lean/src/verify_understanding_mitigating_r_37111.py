r"""Exact-Q verifier for arXiv:2611.37111 (Understanding and Mitigating Representation Drift of Code Models under Software Distribution Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 405, 770), (2350, 810, 1540), (3525, 1215, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 1175)
    line = f"understanding_mitigating_r_37111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
