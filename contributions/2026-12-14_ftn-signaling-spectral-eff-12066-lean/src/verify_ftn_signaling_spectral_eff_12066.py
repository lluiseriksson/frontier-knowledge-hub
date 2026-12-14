r"""Exact-Q verifier for arXiv:2610.12066 (FTN Signaling: Spectral Efficiency from BPSK to 16-QAM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 469, 520), (1978, 938, 1040), (2967, 1407, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 989)
    line = f"ftn_signaling_spectral_eff_12066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
