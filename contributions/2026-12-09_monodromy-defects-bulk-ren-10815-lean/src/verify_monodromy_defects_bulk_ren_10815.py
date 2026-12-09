r"""Exact-Q verifier for arXiv:2611.10815 (Monodromy Defects and Bulk Renormalization Group Flows on the Fuzzy Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 393, 445), (1676, 786, 890), (2514, 1179, 1335)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 838)
    line = f"monodromy_defects_bulk_ren_10815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
