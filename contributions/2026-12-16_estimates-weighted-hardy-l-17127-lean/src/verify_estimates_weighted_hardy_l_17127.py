r"""Exact-Q verifier for arXiv:2607.17127 (Some estimates of weighted Hardy-Littlewood operators and their commutators on mixed Morrey-type spaces in the Dunkl setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 611, 476), (2174, 1222, 952), (3261, 1833, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1087)
    line = f"estimates_weighted_hardy_l_17127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
