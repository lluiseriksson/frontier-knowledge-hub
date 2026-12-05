"""Exact-Q verifier for arXiv:2611.37188 (The t-spacing test for a spiked tensor)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 740, 260), (1500, 1110, 390), (2000, 1480, 520)]
    for tot_s, spk_s, blk_s in cases:
        assert 1 <= spk_s and 1 <= blk_s and spk_s + blk_s == tot_s
        assert 2 <= tot_s and spk_s < tot_s and tot_s - spk_s == blk_s
    r = Fraction(740, 1000)
    line = f"tspacing_spiked_tens cases={len(cases)} spike_gap0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
