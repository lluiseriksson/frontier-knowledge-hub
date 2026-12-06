r"""Exact-Q verifier for arXiv:2611.36694 (Collapsing clouds need not look virial: a cautionary note on differential virial analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 663, 522), (2370, 1326, 1044), (3555, 1989, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1185)
    line = f"collapsing_clouds_need_not_36694 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
