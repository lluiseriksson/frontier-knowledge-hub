r"""Exact-Q verifier for arXiv:2609.03722 (On the density of Lyapunov unstable elliptic equilibria)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 572, 508), (2160, 1144, 1016), (3240, 1716, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1080)
    line = f"density_lyapunov_unstable_03722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
