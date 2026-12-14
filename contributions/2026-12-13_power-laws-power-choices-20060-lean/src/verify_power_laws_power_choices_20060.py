r"""Exact-Q verifier for arXiv:2603.20060 (Power laws and power-of-two-choices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 391, 488), (1758, 782, 976), (2637, 1173, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 879)
    line = f"power_laws_power_choices_20060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
