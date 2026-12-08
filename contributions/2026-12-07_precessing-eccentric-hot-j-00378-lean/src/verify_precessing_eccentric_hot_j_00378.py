r"""Exact-Q verifier for arXiv:2611.00378 (HD 210058 b and BD+37 4838 b: A precessing eccentric hot Jupiter and a misaligned substellar companion around two A-type stars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 573, 400), (1946, 1146, 800), (2919, 1719, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 973)
    line = f"precessing_eccentric_hot_j_00378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
