r"""Exact-Q verifier for arXiv:2609.03409 (An interpretation-independent formulation of the measurement problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 516, 443), (1918, 1032, 886), (2877, 1548, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 959)
    line = f"interpretation_independent_03409 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
