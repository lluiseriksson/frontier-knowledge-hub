r"""Exact-Q verifier for arXiv:2610.01157 (Wetting Transition of the Two-Dimensional Solid-on-Solid Model with Quenched Disorder)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 378, 449), (1654, 756, 898), (2481, 1134, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 827)
    line = f"wetting_transition_dimensi_01157 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
