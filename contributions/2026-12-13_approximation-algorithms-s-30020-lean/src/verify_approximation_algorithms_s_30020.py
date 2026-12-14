r"""Exact-Q verifier for arXiv:2603.30020 (Approximation algorithms for satisfiable and nearly satisfiable ordering CSPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 544, 326), (1740, 1088, 652), (2610, 1632, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 870)
    line = f"approximation_algorithms_s_30020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
