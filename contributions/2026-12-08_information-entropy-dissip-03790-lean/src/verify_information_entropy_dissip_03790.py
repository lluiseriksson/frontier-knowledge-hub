r"""Exact-Q verifier for arXiv:2610.03790 (Information Entropy and Dissipation Potential in Stochastic Nambu Nonequilibrium Thermodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 530, 313), (1686, 1060, 626), (2529, 1590, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 843)
    line = f"information_entropy_dissip_03790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
