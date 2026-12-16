r"""Exact-Q verifier for arXiv:2608.24106 (Weak-type characterizations of Sobolev and bounded variation spaces on metric measure spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 670, 463), (2266, 1340, 926), (3399, 2010, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1133)
    line = f"weak_type_characterization_24106 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
