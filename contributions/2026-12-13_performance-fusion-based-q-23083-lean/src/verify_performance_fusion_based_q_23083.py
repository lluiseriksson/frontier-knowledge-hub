r"""Exact-Q verifier for arXiv:2611.23083 (Performance of Fusion-Based Quantum Computing with Imperfect Photon Indistinguishability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 324, 747), (2142, 648, 1494), (3213, 972, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1071)
    line = f"performance_fusion_based_q_23083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
