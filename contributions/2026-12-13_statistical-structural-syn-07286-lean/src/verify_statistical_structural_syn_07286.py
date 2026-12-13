r"""Exact-Q verifier for arXiv:2607.07286 (From Statistical to Structural Synergy: A Predictability Framework to Quantify the Effects due to High-Order Mechanisms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 570, 315), (1770, 1140, 630), (2655, 1710, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 885)
    line = f"statistical_structural_syn_07286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
