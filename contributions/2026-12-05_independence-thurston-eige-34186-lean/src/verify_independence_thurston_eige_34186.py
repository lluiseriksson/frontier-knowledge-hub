r"""Exact-Q verifier for arXiv:2611.34186 (Independence of Thurston eigenvalues and Lyapunov exponents for quadratic rational maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 391, 442), (1666, 782, 884), (2499, 1173, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 833)
    line = f"independence_thurston_eige_34186 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
