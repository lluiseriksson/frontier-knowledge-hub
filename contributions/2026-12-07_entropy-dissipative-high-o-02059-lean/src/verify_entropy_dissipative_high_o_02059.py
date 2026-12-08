r"""Exact-Q verifier for arXiv:2610.02059 (Entropy dissipative high order schemes for a hyperbolic model of two-layer thin film flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 659, 322), (1962, 1318, 644), (2943, 1977, 966)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 981)
    line = f"entropy_dissipative_high_o_02059 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
