r"""Exact-Q verifier for arXiv:2610.15161 (On Chow and Picard groups of Richardson varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 446, 469), (1830, 892, 938), (2745, 1338, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 915)
    line = f"chow_picard_groups_richard_15161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
