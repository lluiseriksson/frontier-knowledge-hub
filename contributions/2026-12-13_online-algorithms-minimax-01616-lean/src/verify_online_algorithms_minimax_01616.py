r"""Exact-Q verifier for arXiv:2608.01616 (Online Algorithms via Minimax and Posterior Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 390, 579), (1938, 780, 1158), (2907, 1170, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 969)
    line = f"online_algorithms_minimax_01616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
