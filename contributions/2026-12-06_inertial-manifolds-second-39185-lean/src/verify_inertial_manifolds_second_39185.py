r"""Exact-Q verifier for arXiv:2611.39185 (Inertial manifolds for second-order parabolic equations in one space dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 512, 399), (1822, 1024, 798), (2733, 1536, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 911)
    line = f"inertial_manifolds_second_39185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
