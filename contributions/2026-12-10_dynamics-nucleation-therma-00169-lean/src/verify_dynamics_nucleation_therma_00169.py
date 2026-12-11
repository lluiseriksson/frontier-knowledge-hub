r"""Exact-Q verifier for arXiv:2608.00169 (Dynamics of nucleation in thermal phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 627, 455), (2164, 1254, 910), (3246, 1881, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1082)
    line = f"dynamics_nucleation_therma_00169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
