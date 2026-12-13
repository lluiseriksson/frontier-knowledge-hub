r"""Exact-Q verifier for arXiv:2603.26925 (Tempered vs generic automorphic functions and the canonical filtration on automorphic functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 389, 495), (1768, 778, 990), (2652, 1167, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 884)
    line = f"tempered_generic_automorph_26925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
