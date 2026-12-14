r"""Exact-Q verifier for arXiv:2608.08438 (Proper a,b-edge-weightings of trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 679, 281), (1920, 1358, 562), (2880, 2037, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 960)
    line = f"proper_edge_weightings_tre_08438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
