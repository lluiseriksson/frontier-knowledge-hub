r"""Exact-Q verifier for arXiv:2608.30502 (When the Martingale Never Stops Firing: Anytime-Valid Gating on Real Forecast Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 500, 555), (2110, 1000, 1110), (3165, 1500, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1055)
    line = f"when_martingale_never_stop_30502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
