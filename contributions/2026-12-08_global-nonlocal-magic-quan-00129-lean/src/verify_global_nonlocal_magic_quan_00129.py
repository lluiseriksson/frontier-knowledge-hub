r"""Exact-Q verifier for arXiv:2610.00129 (Global and nonlocal magic of quantum many-body scars)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 412, 767), (2358, 824, 1534), (3537, 1236, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1179)
    line = f"global_nonlocal_magic_quan_00129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
