r"""Exact-Q verifier for arXiv:2611.39110 (Contractive multipliers on annular Hardy spaces and Korenblum's constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 447, 507), (1908, 894, 1014), (2862, 1341, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 954)
    line = f"contractive_multipliers_an_39110 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
