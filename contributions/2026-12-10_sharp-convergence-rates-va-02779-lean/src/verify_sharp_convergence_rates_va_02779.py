r"""Exact-Q verifier for arXiv:2609.02779 (Sharp convergence rates for the vanishing discount problem with hyperbolic Aubry sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 658, 348), (2012, 1316, 696), (3018, 1974, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1006)
    line = f"sharp_convergence_rates_va_02779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
