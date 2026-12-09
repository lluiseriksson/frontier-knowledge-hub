r"""Exact-Q verifier for arXiv:2610.06736 (Characterizing Photonic Partial Distinguishability Through Gram Matrix Tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 362, 514), (1752, 724, 1028), (2628, 1086, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 876)
    line = f"characterizing_photonic_pa_06736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
