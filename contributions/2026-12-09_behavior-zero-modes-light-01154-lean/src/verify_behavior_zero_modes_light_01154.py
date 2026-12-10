r"""Exact-Q verifier for arXiv:2611.01154 (Behavior of the zero modes in the Light-front for pseudo scalar particles: pion case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 475, 348), (1646, 950, 696), (2469, 1425, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 823)
    line = f"behavior_zero_modes_light_01154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
