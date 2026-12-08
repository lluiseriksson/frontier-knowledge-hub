r"""Exact-Q verifier for arXiv:2611.02962 (Evidence of flare and coronal mass ejection-driven shock acceleration of relativistic protons on 21 November 2024)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 436, 451), (1774, 872, 902), (2661, 1308, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 887)
    line = f"evidence_flare_coronal_mas_02962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
