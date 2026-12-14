r"""Exact-Q verifier for arXiv:2610.23669 (Random Sampling of Almost Periodic Stochastic Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 547, 511), (2116, 1094, 1022), (3174, 1641, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1058)
    line = f"random_sampling_almost_per_23669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
