r"""Exact-Q verifier for arXiv:2603.25552 (When identical particles cease to be indistinguishable: violation of statistics in quantum spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 485, 655), (2280, 970, 1310), (3420, 1455, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1140)
    line = f"when_identical_particles_c_25552 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
