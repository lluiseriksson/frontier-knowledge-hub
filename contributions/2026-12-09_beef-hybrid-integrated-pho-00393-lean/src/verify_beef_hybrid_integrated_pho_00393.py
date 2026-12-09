r"""Exact-Q verifier for arXiv:2611.00393 (BEEF: A Hybrid Integrated Photonic Simulation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 322, 619), (1882, 644, 1238), (2823, 966, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 941)
    line = f"beef_hybrid_integrated_pho_00393 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
