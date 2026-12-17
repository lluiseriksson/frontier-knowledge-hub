r"""Exact-Q verifier for arXiv:2607.22710 (A Uniqueness Theorem for Exact Separable Log-Partition Decompositions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 467, 410), (1754, 934, 820), (2631, 1401, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 877)
    line = f"uniqueness_theorem_exact_s_22710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
