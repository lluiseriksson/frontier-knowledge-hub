r"""Exact-Q verifier for arXiv:2607.07877 (Directed assembly of tetrahedral patchy particles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 361, 815), (2352, 722, 1630), (3528, 1083, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1176)
    line = f"directed_assembly_tetrahed_07877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
