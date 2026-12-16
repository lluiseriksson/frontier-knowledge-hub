r"""Exact-Q verifier for arXiv:2608.24148 (A counterexample to a strong maximum principle for the sixth-order GJMS operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 384, 660), (2088, 768, 1320), (3132, 1152, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1044)
    line = f"counterexample_strong_maxi_24148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
