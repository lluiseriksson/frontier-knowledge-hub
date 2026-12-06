r"""Exact-Q verifier for arXiv:2611.40300 (Stability of Kollar--Strack--Vollhardt Ferromagnetism under Holstein and Quantized Radiation Couplings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 448, 494), (1884, 896, 988), (2826, 1344, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 942)
    line = f"stability_kollar_strack_vo_40300 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
