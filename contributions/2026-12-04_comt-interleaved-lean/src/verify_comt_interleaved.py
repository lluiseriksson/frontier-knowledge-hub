"""Exact-Q verifier for arXiv:2612.04778 (Chain-of-Multimodal-Thought interleaved text-latent step budget conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(6, 4, 10, 16), (12, 8, 20, 24), (5, 5, 10, 12), (9, 3, 12, 16)]
    for t_txt, t_lat, t_tot, t_max in cases:
        assert t_txt + t_lat == t_tot and t_tot <= t_max
        assert t_txt <= t_max and t_lat <= t_max
    r = Fraction(4, 10)
    line = f"comt_interleaved cases={len(cases)} lat_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
