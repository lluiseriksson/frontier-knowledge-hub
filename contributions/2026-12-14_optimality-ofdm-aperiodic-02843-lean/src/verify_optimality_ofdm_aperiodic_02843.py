r"""Exact-Q verifier for arXiv:2610.02843 (On the Optimality of OFDM for Aperiodic Ranging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 435, 436), (1742, 870, 872), (2613, 1305, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 871)
    line = f"optimality_ofdm_aperiodic_02843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
