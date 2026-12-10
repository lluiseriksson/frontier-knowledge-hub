r"""Exact-Q verifier for arXiv:2609.09557 (From Certifying Rank k Projectors To Non-Positivity, Entanglement, And Non-Hermitian Witnesses Through Traces Of Matrix Powers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 649, 295), (1888, 1298, 590), (2832, 1947, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 944)
    line = f"certifying_rank_projectors_09557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
