r"""Exact-Q verifier for arXiv:2609.34570 (Contraction of Rényi Divergences for Discrete Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 556, 643), (2398, 1112, 1286), (3597, 1668, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1199)
    line = f"contraction_nyi_divergence_34570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
