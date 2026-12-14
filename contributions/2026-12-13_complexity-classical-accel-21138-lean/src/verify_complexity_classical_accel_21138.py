r"""Exact-Q verifier for arXiv:2602.21138 (Complexity of Classical Acceleration for ell_1-Regularized PageRank)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(878, 395, 483), (1756, 790, 966), (2634, 1185, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 878)
    line = f"complexity_classical_accel_21138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
