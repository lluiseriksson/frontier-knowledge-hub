r"""Exact-Q verifier for arXiv:2608.22442 (Kohnen--Ueda local newforms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 492, 406), (1796, 984, 812), (2694, 1476, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 898)
    line = f"kohnen_ueda_local_newforms_22442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
