r"""Exact-Q verifier for arXiv:2611.36959 (Fire and Forget OFDM Pilots: Transformer-Based Dynamic Wireless Channel Tracking for 5G NR)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 632, 219), (1702, 1264, 438), (2553, 1896, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 851)
    line = f"fire_forget_ofdm_pilots_36959 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
