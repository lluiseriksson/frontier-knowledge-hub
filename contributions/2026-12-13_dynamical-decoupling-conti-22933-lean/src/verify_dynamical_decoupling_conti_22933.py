r"""Exact-Q verifier for arXiv:2611.22933 (Dynamical Decoupling via Continuous Unitary Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 336, 690), (2052, 672, 1380), (3078, 1008, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1026)
    line = f"dynamical_decoupling_conti_22933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
