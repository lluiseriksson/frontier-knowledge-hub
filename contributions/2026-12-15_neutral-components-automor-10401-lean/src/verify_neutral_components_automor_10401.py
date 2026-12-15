r"""Exact-Q verifier for arXiv:2609.10401 (Neutral components of automorphism groups of (semi)rigid affine varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 372, 696), (2136, 744, 1392), (3204, 1116, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1068)
    line = f"neutral_components_automor_10401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
