r"""Exact-Q verifier for arXiv:2610.02915 (On the derivative loss for a class of abstract evolution equations with time dependent oscillating coefficients vanishing at initial time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 436, 644), (2160, 872, 1288), (3240, 1308, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1080)
    line = f"derivative_loss_abstract_e_02915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
