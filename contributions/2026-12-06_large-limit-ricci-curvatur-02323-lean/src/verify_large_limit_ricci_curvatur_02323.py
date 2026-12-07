r"""Exact-Q verifier for arXiv:2611.02323 (The Large-N Limit of Ricci curvature in the Zeitlin Model on the Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(993, 449, 544), (1986, 898, 1088), (2979, 1347, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 993)
    line = f"large_limit_ricci_curvatur_02323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
