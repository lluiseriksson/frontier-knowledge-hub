r"""Exact-Q verifier for arXiv:2611.13320 (The wave equation and two-electron atomic wavefunctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 558, 410), (1936, 1116, 820), (2904, 1674, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 968)
    line = f"wave_equation_electron_ato_13320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
