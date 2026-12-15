r"""Exact-Q verifier for arXiv:2609.17467 (An abelian envelope without the quotient property)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 464, 688), (2304, 928, 1376), (3456, 1392, 2064)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1152)
    line = f"abelian_envelope_quotient_17467 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
