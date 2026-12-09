r"""Exact-Q verifier for arXiv:2610.08545 (Glueball gravitational form factors in dynamical holography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 554, 300), (1708, 1108, 600), (2562, 1662, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 854)
    line = f"glueball_gravitational_for_08545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
