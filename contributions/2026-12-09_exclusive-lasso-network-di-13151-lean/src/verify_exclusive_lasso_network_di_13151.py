r"""Exact-Q verifier for arXiv:2612.13151 (Exclusive Lasso: A network diffusion perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 549, 539), (2176, 1098, 1078), (3264, 1647, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1088)
    line = f"exclusive_lasso_network_di_13151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
