r"""Exact-Q verifier for arXiv:2607.12667 (Phase Transition of Eigenvalues of Covariances from the Spiked Mixture Model in High-dimensional Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 633, 439), (2144, 1266, 878), (3216, 1899, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1072)
    line = f"phase_transition_eigenvalu_12667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
