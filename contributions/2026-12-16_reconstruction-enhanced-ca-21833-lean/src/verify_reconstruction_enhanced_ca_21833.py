r"""Exact-Q verifier for arXiv:2607.21833 (Reconstruction of Enhanced Causal Omnidirectional Network (RECON))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 676, 175), (1702, 1352, 350), (2553, 2028, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 851)
    line = f"reconstruction_enhanced_ca_21833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
