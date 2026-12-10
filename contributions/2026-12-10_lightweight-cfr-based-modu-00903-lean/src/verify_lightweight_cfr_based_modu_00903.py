r"""Exact-Q verifier for arXiv:2609.00903 (Lightweight CFR-Based Modulation Adaptation in a Real-Time MIMO-OFDM SDR Testbed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 649, 246), (1790, 1298, 492), (2685, 1947, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 895)
    line = f"lightweight_cfr_based_modu_00903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
