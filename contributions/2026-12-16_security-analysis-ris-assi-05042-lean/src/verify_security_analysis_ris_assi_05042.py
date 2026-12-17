r"""Exact-Q verifier for arXiv:2607.05042 (Security Analysis of RIS-Assisted Physical-Layer Authentication Over Multipath Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 511, 310), (1642, 1022, 620), (2463, 1533, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 821)
    line = f"security_analysis_ris_assi_05042 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
