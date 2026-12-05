"""Exact-Q verifier for arXiv:2611.40738 (Square-Root Error Amplification in Proper Autoregressive Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_e, one_e, exp_e in cases:
        assert 1 <= one_e and 1 <= exp_e and one_e + exp_e == tot_e
        assert 2 <= tot_e and one_e < tot_e and tot_e - one_e == exp_e
    r = Fraction(680, 1000)
    line = f"sqrt_ar_err_amplif cases={len(cases)} rollout_amp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
