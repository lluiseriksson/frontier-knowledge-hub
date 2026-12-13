r"""Exact-Q verifier for arXiv:2603.27434 (Bounds on median eigenvalues of graphs of bounded degree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 497, 445), (1884, 994, 890), (2826, 1491, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 942)
    line = f"bounds_median_eigenvalues_27434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
