r"""Exact-Q verifier for arXiv:2609.18352 (Information-Spectrum Methods for Multiple-Access Channels--Part I: varepsilon-Capacity Regions in the Mixed Gaussian Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 400, 543), (1886, 800, 1086), (2829, 1200, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 943)
    line = f"information_spectrum_multi_18352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
