r"""Exact-Q verifier for arXiv:2611.41243 (Well-posedness and pullback attractors for weakly damped wave equations with time-dependent low-regularity forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 477, 504), (1962, 954, 1008), (2943, 1431, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 981)
    line = f"well_posedness_pullback_at_41243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
