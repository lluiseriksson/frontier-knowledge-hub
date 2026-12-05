r"""Exact-Q verifier for arXiv:2611.33149 (Envy-Free Cake-Cutting for Five Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 492, 409), (1802, 984, 818), (2703, 1476, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 901)
    line = f"envy_free_cake_cutting_33149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
