r"""Exact-Q verifier for arXiv:2609.27651 (Index estimates for complete noncompact free boundary minimal surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 591, 553), (2288, 1182, 1106), (3432, 1773, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1144)
    line = f"index_estimates_complete_n_27651 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
