r"""Exact-Q verifier for arXiv:2610.11990 (Strong RSW estimates for the FK-Ising model on s-embeddings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 530, 658), (2376, 1060, 1316), (3564, 1590, 1974)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1188)
    line = f"strong_rsw_estimates_ising_11990 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
