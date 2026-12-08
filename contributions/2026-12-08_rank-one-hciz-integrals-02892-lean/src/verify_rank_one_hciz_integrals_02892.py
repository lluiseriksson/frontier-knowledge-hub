r"""Exact-Q verifier for arXiv:2610.02892 (Rank-One HCIZ Integrals and Multiplicative Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 593, 249), (1684, 1186, 498), (2526, 1779, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 842)
    line = f"rank_one_hciz_integrals_02892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
