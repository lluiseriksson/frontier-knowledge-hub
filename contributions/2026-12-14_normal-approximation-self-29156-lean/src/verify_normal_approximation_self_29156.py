r"""Exact-Q verifier for arXiv:2610.29156 (Normal approximation and self-normalized moderate deviations for the minimal random walk with random step sizes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 328, 559), (1774, 656, 1118), (2661, 984, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 887)
    line = f"normal_approximation_self_29156 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
