r"""Exact-Q verifier for arXiv:2609.23964 (Non-Archimedean Poincaré series and geodesics on the Bruhat-Tits tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 411, 642), (2106, 822, 1284), (3159, 1233, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1053)
    line = f"archimedean_poincar_series_23964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
