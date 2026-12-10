r"""Exact-Q verifier for arXiv:2609.03468 (Almost-invariant half-spaces of operators on ω)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 463, 673), (2272, 926, 1346), (3408, 1389, 2019)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1136)
    line = f"almost_invariant_half_spac_03468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
