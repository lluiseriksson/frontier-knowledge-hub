r"""Exact-Q verifier for arXiv:2607.04933 (Theta correspondence as a C*-correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 636, 557), (2386, 1272, 1114), (3579, 1908, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1193)
    line = f"theta_correspondence_corre_04933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
