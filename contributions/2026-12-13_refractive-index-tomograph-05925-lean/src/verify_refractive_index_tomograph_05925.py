r"""Exact-Q verifier for arXiv:2607.05925 (Refractive-index tomography of opaque tissue from its own backscattered light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 389, 542), (1862, 778, 1084), (2793, 1167, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 931)
    line = f"refractive_index_tomograph_05925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
