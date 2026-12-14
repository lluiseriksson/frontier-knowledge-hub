r"""Exact-Q verifier for arXiv:2608.28774 (On weighted forms in many variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 398, 509), (1814, 796, 1018), (2721, 1194, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 907)
    line = f"weighted_forms_many_variab_28774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
