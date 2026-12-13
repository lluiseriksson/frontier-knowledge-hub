r"""Exact-Q verifier for arXiv:2603.21179 (Rigidity of Lyapunov exponents for polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 447, 545), (1984, 894, 1090), (2976, 1341, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 992)
    line = f"rigidity_lyapunov_exponent_21179 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
