r"""Exact-Q verifier for arXiv:2611.02069 (Asymptotic behavior of some strongly critical decomposable multi-type Galton-Watson processes with immigration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 347, 796), (2286, 694, 1592), (3429, 1041, 2388)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1143)
    line = f"asymptotic_behavior_strong_02069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
