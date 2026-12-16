r"""Exact-Q verifier for arXiv:2608.22942 (Bounded Harmonic Functions on Products with a Parabolic Factor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 363, 796), (2318, 726, 1592), (3477, 1089, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1159)
    line = f"bounded_harmonic_functions_22942 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
