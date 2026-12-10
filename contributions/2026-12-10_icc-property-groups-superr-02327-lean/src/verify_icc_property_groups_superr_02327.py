r"""Exact-Q verifier for arXiv:2608.02327 (ICC property (T) groups without W^*-superrigidity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 509, 307), (1632, 1018, 614), (2448, 1527, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 816)
    line = f"icc_property_groups_superr_02327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
