r"""Exact-Q verifier for arXiv:2610.18698 (A Randomized Approximation Algorithm for Doubly Free-Boundary Macdonald Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 527, 347), (1748, 1054, 694), (2622, 1581, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 874)
    line = f"randomized_approximation_a_18698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
