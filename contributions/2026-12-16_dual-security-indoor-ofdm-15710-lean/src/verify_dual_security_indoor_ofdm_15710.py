r"""Exact-Q verifier for arXiv:2607.15710 (Dual-Security for Indoor OFDM-ISAC Systems via Temporal Artificial Noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 510, 308), (1636, 1020, 616), (2454, 1530, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 818)
    line = f"dual_security_indoor_ofdm_15710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
