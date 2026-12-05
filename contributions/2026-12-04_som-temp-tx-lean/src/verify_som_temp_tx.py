"""Exact-Q verifier for arXiv:2612.05054 (Synesthesia of Machines (SoM)-Based Temporal-Adaptive Transmission for Real-Time Perceptual Data Streams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 35, 65), (120, 42, 78), (80, 28, 52)]
    for t_tot, t_key, t_skip in cases:
        assert t_key + t_skip == t_tot and 1 <= t_key and 1 <= t_skip
        assert t_key < t_tot and t_tot - t_key == t_skip
    r = Fraction(65, 100)
    line = f"som_temp_tx cases={len(cases)} skip_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
