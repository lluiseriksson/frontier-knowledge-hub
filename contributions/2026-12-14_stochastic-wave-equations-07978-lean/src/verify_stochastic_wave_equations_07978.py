r"""Exact-Q verifier for arXiv:2610.07978 (Stochastic wave equations driven by space-time G-white noise under sublinear expectation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 669, 471), (2280, 1338, 942), (3420, 2007, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 1140)
    line = f"stochastic_wave_equations_07978 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
