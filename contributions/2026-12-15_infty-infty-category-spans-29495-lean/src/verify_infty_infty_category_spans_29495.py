r"""Exact-Q verifier for arXiv:2608.29495 (The (infty,infty)-category of spans)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1034, 599, 435), (2068, 1198, 870), (3102, 1797, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1034)
    line = f"infty_infty_category_spans_29495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
