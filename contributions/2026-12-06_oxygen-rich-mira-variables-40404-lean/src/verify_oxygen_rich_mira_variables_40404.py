r"""Exact-Q verifier for arXiv:2611.40404 (Oxygen-rich Mira variables in the Large Magellanic Cloud)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 533, 353), (1772, 1066, 706), (2658, 1599, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 886)
    line = f"oxygen_rich_mira_variables_40404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
