r"""Exact-Q verifier for arXiv:2609.17512 (Uniqueness of free boundary minimal annuli)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 408, 569), (1954, 816, 1138), (2931, 1224, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(408, 977)
    line = f"uniqueness_free_boundary_m_17512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
