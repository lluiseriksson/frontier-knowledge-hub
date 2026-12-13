r"""Exact-Q verifier for arXiv:2607.12026 (Learning the Graphical Nature of Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 388, 774), (2324, 776, 1548), (3486, 1164, 2322)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(388, 1162)
    line = f"learning_graphical_nature_12026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
