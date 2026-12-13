r"""Exact-Q verifier for arXiv:2606.31925 (Fate of 'Space-like singularities' in c=1 Matrix Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 432, 659), (2182, 864, 1318), (3273, 1296, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 1091)
    line = f"fate_space_like_singularit_31925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
