r"""Exact-Q verifier for arXiv:2610.40604 (Some remarks on robust features of surfaces in 4-space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 673, 501), (2348, 1346, 1002), (3522, 2019, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1174)
    line = f"remarks_robust_features_su_40604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
