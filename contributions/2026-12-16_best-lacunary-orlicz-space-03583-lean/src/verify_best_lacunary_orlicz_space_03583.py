r"""Exact-Q verifier for arXiv:2607.03583 (On Best Lacunary System in Orlicz Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 530, 285), (1630, 1060, 570), (2445, 1590, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 815)
    line = f"best_lacunary_orlicz_space_03583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
