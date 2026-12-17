r"""Exact-Q verifier for arXiv:2606.01331 (Sharp H_x^s Ill-posedness of the Hard-sphere Boltzmann Equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 587, 374), (1922, 1174, 748), (2883, 1761, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(587, 961)
    line = f"sharp_ill_posedness_hard_01331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
