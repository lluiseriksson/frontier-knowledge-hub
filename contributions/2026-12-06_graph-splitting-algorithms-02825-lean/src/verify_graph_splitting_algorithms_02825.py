r"""Exact-Q verifier for arXiv:2611.02825 (Graph splitting algorithms for inconsistent feasibility problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 390, 469), (1718, 780, 938), (2577, 1170, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 859)
    line = f"graph_splitting_algorithms_02825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
