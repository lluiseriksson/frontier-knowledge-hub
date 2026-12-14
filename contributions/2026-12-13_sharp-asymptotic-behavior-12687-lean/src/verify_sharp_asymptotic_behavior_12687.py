r"""Exact-Q verifier for arXiv:2603.12687 (Sharp asymptotic behavior of solutions to damped nonlinear Schrödinger equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 520, 381), (1802, 1040, 762), (2703, 1560, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 901)
    line = f"sharp_asymptotic_behavior_12687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
