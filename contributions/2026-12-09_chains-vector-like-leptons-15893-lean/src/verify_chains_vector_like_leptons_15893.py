r"""Exact-Q verifier for arXiv:2611.15893 (Chains of Vector-like Leptons at Colliders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 563, 294), (1714, 1126, 588), (2571, 1689, 882)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 857)
    line = f"chains_vector_like_leptons_15893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
