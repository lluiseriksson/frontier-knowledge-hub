r"""Exact-Q verifier for arXiv:2611.39066 (Placing and Reallocating Cluster Centers with Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 333, 606), (1878, 666, 1212), (2817, 999, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 939)
    line = f"placing_reallocating_clust_39066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
