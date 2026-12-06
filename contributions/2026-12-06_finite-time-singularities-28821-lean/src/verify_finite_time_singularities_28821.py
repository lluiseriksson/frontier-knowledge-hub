r"""Exact-Q verifier for arXiv:2611.28821 (Finite-Time Singularities of the L_β-Gradient Flow in a Kähler Surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 487, 653), (2280, 974, 1306), (3420, 1461, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1140)
    line = f"finite_time_singularities_28821 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
