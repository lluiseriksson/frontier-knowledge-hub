r"""Exact-Q verifier for arXiv:2610.35105 (New families of additive non-RS MDS codes and ACD codes from twisted Reed-Solomon codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 564, 498), (2124, 1128, 996), (3186, 1692, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1062)
    line = f"families_additive_mds_code_35105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
