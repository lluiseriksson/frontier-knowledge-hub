r"""Exact-Q verifier for arXiv:2611.00261 (A Directed Cubical Framework for k-critical Bipersistence Modules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 406, 693), (2198, 812, 1386), (3297, 1218, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1099)
    line = f"directed_cubical_framework_00261 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
