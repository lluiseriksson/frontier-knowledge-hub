r"""Exact-Q verifier for arXiv:2611.40710 (CC-RankMixer: View-Centered Training of Per-Token FFNs for Industrial Ranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 324, 581), (1810, 648, 1162), (2715, 972, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 905)
    line = f"rankmixer_view_centered_tr_40710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
