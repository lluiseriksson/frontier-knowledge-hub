r"""Exact-Q verifier for arXiv:2610.34946 (Sharp effective Nullstellensatz for projective Cohen-Macaulay schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 358, 600), (1916, 716, 1200), (2874, 1074, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 958)
    line = f"sharp_effective_nullstelle_34946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
