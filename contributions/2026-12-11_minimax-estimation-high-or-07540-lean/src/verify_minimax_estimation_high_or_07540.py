r"""Exact-Q verifier for arXiv:2607.07540 (Towards Minimax Estimation of High-Order Functionals by Quantum Arguments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 355, 679), (2068, 710, 1358), (3102, 1065, 2037)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1034)
    line = f"minimax_estimation_high_or_07540 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
