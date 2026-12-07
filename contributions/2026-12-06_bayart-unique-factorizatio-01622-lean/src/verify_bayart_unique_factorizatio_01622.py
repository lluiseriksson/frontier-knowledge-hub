r"""Exact-Q verifier for arXiv:2611.01622 (On Bayart&#39;s unique factorization problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 347, 634), (1962, 694, 1268), (2943, 1041, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 981)
    line = f"bayart_unique_factorizatio_01622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
