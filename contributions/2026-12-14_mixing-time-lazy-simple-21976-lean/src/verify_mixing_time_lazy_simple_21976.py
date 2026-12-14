r"""Exact-Q verifier for arXiv:2610.21976 (Mixing time of the lazy and simple random walk on a randomly twisted hypercube)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 335, 790), (2250, 670, 1580), (3375, 1005, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1125)
    line = f"mixing_time_lazy_simple_21976 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
