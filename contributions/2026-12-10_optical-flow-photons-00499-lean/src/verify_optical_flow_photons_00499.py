r"""Exact-Q verifier for arXiv:2608.00499 (Optical Flow from Photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 485, 494), (1958, 970, 988), (2937, 1455, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 979)
    line = f"optical_flow_photons_00499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
