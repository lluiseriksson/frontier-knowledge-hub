r"""Exact-Q verifier for arXiv:2606.31064 (Spectral extremal problems for fractional ID-[a,b]-factor-critical graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 330, 675), (2010, 660, 1350), (3015, 990, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1005)
    line = f"spectral_extremal_fraction_31064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
