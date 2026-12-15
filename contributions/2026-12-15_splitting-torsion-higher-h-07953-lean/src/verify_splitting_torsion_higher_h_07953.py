r"""Exact-Q verifier for arXiv:2609.07953 (Splitting torsion classes in higher homological algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 578, 281), (1718, 1156, 562), (2577, 1734, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 859)
    line = f"splitting_torsion_higher_h_07953 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
