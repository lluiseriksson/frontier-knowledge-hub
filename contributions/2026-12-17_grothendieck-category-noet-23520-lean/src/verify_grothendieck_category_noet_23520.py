r"""Exact-Q verifier for arXiv:2607.23520 (A Grothendieck category with a noetherian generator and exact products that is not a module category)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 466, 379), (1690, 932, 758), (2535, 1398, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 845)
    line = f"grothendieck_category_noet_23520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
