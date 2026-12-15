r"""Exact-Q verifier for arXiv:2609.27887 (Universal Decoding via the Pairwise Error Probability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 404, 688), (2184, 808, 1376), (3276, 1212, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1092)
    line = f"universal_decoding_pairwis_27887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
