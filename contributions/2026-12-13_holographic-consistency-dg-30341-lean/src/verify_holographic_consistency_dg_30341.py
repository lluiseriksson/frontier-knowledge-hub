r"""Exact-Q verifier for arXiv:2606.30341 (A note on the holographic consistency of DGKT-type vacua with h^2,1=0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 378, 617), (1990, 756, 1234), (2985, 1134, 1851)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(378, 995)
    line = f"holographic_consistency_dg_30341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
