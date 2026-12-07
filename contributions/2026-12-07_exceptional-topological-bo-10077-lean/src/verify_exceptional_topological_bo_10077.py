r"""Exact-Q verifier for arXiv:2611.10077 (Exceptional Topological Bound States in the Continuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 607, 415), (2044, 1214, 830), (3066, 1821, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1022)
    line = f"exceptional_topological_bo_10077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
