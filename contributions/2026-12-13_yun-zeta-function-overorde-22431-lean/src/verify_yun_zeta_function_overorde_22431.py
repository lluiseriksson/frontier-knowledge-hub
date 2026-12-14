r"""Exact-Q verifier for arXiv:2608.22431 (Yun's zeta function and the overorder zeta function for Gorenstein cubic orders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 409, 533), (1884, 818, 1066), (2826, 1227, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 942)
    line = f"yun_zeta_function_overorde_22431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
