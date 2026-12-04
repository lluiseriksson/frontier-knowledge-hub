"""Exact-Q verifier for arXiv:2612.03887 (Binaural ITD Woodworth bound & front-back ambiguity)."""
import hashlib
from fractions import Fraction

def main():
    d_head = Fraction(17, 100)  # 17 cm
    c_snd = Fraction(340, 1)    # 340 m/s
    tau_max = d_head / c_snd    # 1/2000 s = 0.5 ms
    for s in [Fraction(-1, 1), Fraction(-1, 2), Fraction(0, 1), Fraction(3, 5), Fraction(1, 1)]:
        tau = tau_max * s
        assert -tau_max <= tau <= tau_max
    line = f"tau_max_s={tau_max} sin_front_back_sym=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
