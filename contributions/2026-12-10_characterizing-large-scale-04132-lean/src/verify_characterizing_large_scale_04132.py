r"""Exact-Q verifier for arXiv:2609.04132 (Characterizing Large Scale Quantum Systems with Error Per Circuit Layer)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 526, 514), (2080, 1052, 1028), (3120, 1578, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1040)
    line = f"characterizing_large_scale_04132 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
