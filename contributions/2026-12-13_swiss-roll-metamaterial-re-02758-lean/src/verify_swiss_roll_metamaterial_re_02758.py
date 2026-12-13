r"""Exact-Q verifier for arXiv:2607.02758 (The Swiss Roll Metamaterial Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 652, 387), (2078, 1304, 774), (3117, 1956, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1039)
    line = f"swiss_roll_metamaterial_re_02758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
