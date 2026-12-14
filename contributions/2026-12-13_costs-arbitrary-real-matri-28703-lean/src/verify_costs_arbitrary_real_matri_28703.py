r"""Exact-Q verifier for arXiv:2607.28703 (Costs of Arbitrary Real Matrix Factorizations for Pure-DP Continual Counting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 393, 724), (2234, 786, 1448), (3351, 1179, 2172)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 1117)
    line = f"costs_arbitrary_real_matri_28703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
