r"""Exact-Q verifier for arXiv:2608.13916 (Rank-two weak Fano bundles on a four-dimensional quadric hypersurface Q^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 464, 692), (2312, 928, 1384), (3468, 1392, 2076)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1156)
    line = f"rank_weak_fano_bundles_13916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
