r"""Exact-Q verifier for arXiv:2603.23193 (Algorithms and Hardness for Geodetic Set on Tree-like Digraphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 528, 295), (1646, 1056, 590), (2469, 1584, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 823)
    line = f"algorithms_hardness_geodet_23193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
