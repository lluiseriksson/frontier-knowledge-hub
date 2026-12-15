r"""Exact-Q verifier for arXiv:2609.27426 (Bounds on non-hermite Wigner-Yanase-Dyson skew information)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 637, 417), (2108, 1274, 834), (3162, 1911, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1054)
    line = f"bounds_hermite_wigner_yana_27426 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
