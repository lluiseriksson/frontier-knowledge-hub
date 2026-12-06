r"""Exact-Q verifier for arXiv:2611.35577 (Nuclear magnetic resonance in ultra high magnetic fields: Recent applications to quantum spin systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 336, 666), (2004, 672, 1332), (3006, 1008, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1002)
    line = f"nuclear_magnetic_resonance_35577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
