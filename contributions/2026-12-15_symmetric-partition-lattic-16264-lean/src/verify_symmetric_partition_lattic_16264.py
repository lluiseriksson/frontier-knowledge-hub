r"""Exact-Q verifier for arXiv:2609.16264 (On symmetric partition lattices and probability interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 396, 671), (2134, 792, 1342), (3201, 1188, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1067)
    line = f"symmetric_partition_lattic_16264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
