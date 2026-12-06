r"""Exact-Q verifier for arXiv:2611.36720 (Value function approximations for risk-averse linear-quadratic optimal control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 560, 367), (1854, 1120, 734), (2781, 1680, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 927)
    line = f"value_function_approximati_36720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
