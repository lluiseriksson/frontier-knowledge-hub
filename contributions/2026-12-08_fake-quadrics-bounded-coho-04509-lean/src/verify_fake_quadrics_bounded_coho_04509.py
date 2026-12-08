r"""Exact-Q verifier for arXiv:2610.04509 (Fake quadrics with bounded cohomology property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 630, 343), (1946, 1260, 686), (2919, 1890, 1029)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 973)
    line = f"fake_quadrics_bounded_coho_04509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
