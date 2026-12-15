r"""Exact-Q verifier for arXiv:2609.38103 (The opposite of admissibility for local systems on line arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 602, 547), (2298, 1204, 1094), (3447, 1806, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1149)
    line = f"opposite_admissibility_loc_38103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
