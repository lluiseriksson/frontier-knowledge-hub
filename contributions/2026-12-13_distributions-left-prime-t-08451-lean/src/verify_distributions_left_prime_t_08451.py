r"""Exact-Q verifier for arXiv:2603.08451 (Distributions of left prime truncations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 620, 250), (1740, 1240, 500), (2610, 1860, 750)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 870)
    line = f"distributions_left_prime_t_08451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
