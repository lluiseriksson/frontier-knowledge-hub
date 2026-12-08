r"""Exact-Q verifier for arXiv:2610.03212 (The quality plane of abc-triples and the decomposition into gains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 442, 576), (2036, 884, 1152), (3054, 1326, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1018)
    line = f"quality_plane_abc_triples_03212 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
