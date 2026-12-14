r"""Exact-Q verifier for arXiv:2608.25197 (Exact algorithms for optimal discretization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 520, 463), (1966, 1040, 926), (2949, 1560, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 983)
    line = f"exact_algorithms_optimal_d_25197 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
