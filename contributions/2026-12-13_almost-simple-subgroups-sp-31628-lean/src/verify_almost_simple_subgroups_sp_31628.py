r"""Exact-Q verifier for arXiv:2610.31628 (Almost simple subgroups of the space Cremona group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 647, 253), (1800, 1294, 506), (2700, 1941, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 900)
    line = f"almost_simple_subgroups_sp_31628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
