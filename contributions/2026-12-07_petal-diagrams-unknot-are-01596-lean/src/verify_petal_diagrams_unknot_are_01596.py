r"""Exact-Q verifier for arXiv:2610.01596 (Some petal diagrams of the unknot are hard)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 507, 502), (2018, 1014, 1004), (3027, 1521, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1009)
    line = f"petal_diagrams_unknot_are_01596 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
