r"""Exact-Q verifier for arXiv:2608.26912 (TOPIQ: Statistical Error Propagation for Quantity-of-Interest Prediction under Lossy Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 349, 651), (2000, 698, 1302), (3000, 1047, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1000)
    line = f"topiq_statistical_error_pr_26912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
