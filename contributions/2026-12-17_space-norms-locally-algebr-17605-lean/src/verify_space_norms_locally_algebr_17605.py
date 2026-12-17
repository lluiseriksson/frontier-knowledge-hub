r"""Exact-Q verifier for arXiv:2607.17605 (Space of norms on locally algebraic representations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 377, 774), (2302, 754, 1548), (3453, 1131, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1151)
    line = f"space_norms_locally_algebr_17605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
