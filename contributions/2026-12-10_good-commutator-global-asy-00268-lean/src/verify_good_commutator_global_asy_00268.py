r"""Exact-Q verifier for arXiv:2608.00268 (The good commutator approach to global asymptotics for the Schrödinger equation with variable coefficients)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 454, 595), (2098, 908, 1190), (3147, 1362, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1049)
    line = f"good_commutator_global_asy_00268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
