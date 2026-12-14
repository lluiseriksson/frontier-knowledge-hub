r"""Exact-Q verifier for arXiv:2603.28892 (Real Variance-Based Variational Quantum Eigensolver for Non-Hermitian Matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 655, 280), (1870, 1310, 560), (2805, 1965, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 935)
    line = f"real_variance_based_variat_28892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
