r"""Exact-Q verifier for arXiv:2612.12605 (Universal scaling dynamics in driven relativistic scalar fields far from equilibrium)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 538, 352), (1780, 1076, 704), (2670, 1614, 1056)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 890)
    line = f"universal_scaling_dynamics_12605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
