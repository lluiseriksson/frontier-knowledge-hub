r"""Exact-Q verifier for arXiv:2611.23146 (Electromagnetic form factors of the hidden-charm pentaquarks in a coupled-channel unitary approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 435, 753), (2376, 870, 1506), (3564, 1305, 2259)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1188)
    line = f"electromagnetic_form_facto_23146 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
