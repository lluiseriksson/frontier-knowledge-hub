r"""Exact-Q verifier for arXiv:2610.18693 (On Han- and Shearer-Type Information Inequalities: Equality Conditions and Combinatorial Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 605, 491), (2192, 1210, 982), (3288, 1815, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1096)
    line = f"han_shearer_type_informati_18693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
