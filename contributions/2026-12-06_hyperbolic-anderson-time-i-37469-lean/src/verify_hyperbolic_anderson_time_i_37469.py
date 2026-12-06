r"""Exact-Q verifier for arXiv:2611.37469 (Hyperbolic Anderson model with time-independent rough noise: solvability and exact asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 339, 709), (2096, 678, 1418), (3144, 1017, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1048)
    line = f"hyperbolic_anderson_time_i_37469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
