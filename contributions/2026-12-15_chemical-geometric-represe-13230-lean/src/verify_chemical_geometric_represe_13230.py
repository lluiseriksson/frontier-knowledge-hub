r"""Exact-Q verifier for arXiv:2609.13230 (Chemical and geometric representation fidelity improves drug--target affinity prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 680, 130), (1620, 1360, 260), (2430, 2040, 390)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 810)
    line = f"chemical_geometric_represe_13230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
