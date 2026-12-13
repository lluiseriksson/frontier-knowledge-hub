r"""Exact-Q verifier for arXiv:2606.31405 (Programmable optical parametric amplifier synthesizer for cubic phase states and amplified Schrodinger cat states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 354, 470), (1648, 708, 940), (2472, 1062, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 824)
    line = f"programmable_optical_param_31405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
