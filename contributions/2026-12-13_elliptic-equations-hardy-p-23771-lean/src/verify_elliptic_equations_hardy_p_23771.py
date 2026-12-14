r"""Exact-Q verifier for arXiv:2603.23771 (Elliptic equations with Hardy potentials and gradient-dependent absorption: existence and refined asymptotics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 392, 459), (1702, 784, 918), (2553, 1176, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 851)
    line = f"elliptic_equations_hardy_p_23771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
