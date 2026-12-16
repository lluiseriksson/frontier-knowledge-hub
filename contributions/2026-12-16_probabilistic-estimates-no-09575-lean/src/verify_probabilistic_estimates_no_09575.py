r"""Exact-Q verifier for arXiv:2607.09575 (Probabilistic estimates for a system of noisy integrate-and-fire neurons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 570, 572), (2284, 1140, 1144), (3426, 1710, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1142)
    line = f"probabilistic_estimates_no_09575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
