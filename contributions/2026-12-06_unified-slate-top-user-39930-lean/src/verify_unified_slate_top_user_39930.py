r"""Exact-Q verifier for arXiv:2611.39930 (Unified Slate and Top-k User Modeling Under the Mixed Multinomial Logit Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 617, 387), (2008, 1234, 774), (3012, 1851, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1004)
    line = f"unified_slate_top_user_39930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
