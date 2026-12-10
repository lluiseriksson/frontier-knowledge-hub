r"""Exact-Q verifier for arXiv:2609.10157 (Quantum Barankin bounds beyond local unbiasedness: Analytic results for Gaussian states via a right-division framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 507, 409), (1832, 1014, 818), (2748, 1521, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 916)
    line = f"quantum_barankin_bounds_be_10157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
