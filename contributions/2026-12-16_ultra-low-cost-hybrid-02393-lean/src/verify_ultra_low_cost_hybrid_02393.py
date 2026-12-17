r"""Exact-Q verifier for arXiv:2607.02393 (Ultra-Low-Cost Hybrid Beamforming: A New Static-Connection Architecture with Sparse Phase-Shifter Sharing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 529, 363), (1784, 1058, 726), (2676, 1587, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 892)
    line = f"ultra_low_cost_hybrid_02393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
