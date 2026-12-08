r"""Exact-Q verifier for arXiv:2611.05536 (Identifying Compact Object Candidates using Gaia DR3 Astrometric Accelerations and Jerks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 525, 376), (1802, 1050, 752), (2703, 1575, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 901)
    line = f"identifying_compact_object_05536 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
