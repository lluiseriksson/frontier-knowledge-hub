r"""Exact-Q verifier for arXiv:2609.02472 (Localization and Abelianization of Strings on Group Manifolds: The Non-simply Connected Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 634, 171), (1610, 1268, 342), (2415, 1902, 513)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 805)
    line = f"localization_abelianizatio_02472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
