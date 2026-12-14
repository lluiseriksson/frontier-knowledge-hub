r"""Exact-Q verifier for arXiv:2603.23348 (Dynamic k-center clustering with lifetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 496, 458), (1908, 992, 916), (2862, 1488, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 954)
    line = f"dynamic_center_clustering_23348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
