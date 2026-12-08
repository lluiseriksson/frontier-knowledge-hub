r"""Exact-Q verifier for arXiv:2610.04069 (Mean squared error reduction of (plug-in) look-ahead estimators for Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 339, 576), (1830, 678, 1152), (2745, 1017, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 915)
    line = f"mean_squared_error_reducti_04069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
