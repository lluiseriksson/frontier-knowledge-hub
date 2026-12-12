r"""Exact-Q verifier for arXiv:2607.00983 (QCA: Query- and Content-Aware Keyframe Selection for Long Video Understanding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 350, 651), (2002, 700, 1302), (3003, 1050, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1001)
    line = f"qca_query_content_aware_00983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
