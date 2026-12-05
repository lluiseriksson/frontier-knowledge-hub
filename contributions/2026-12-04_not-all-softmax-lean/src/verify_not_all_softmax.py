"""Exact-Q verifier for arXiv:2612.06276 (Selective softmax vs linear token-routing exact compute savings)."""
import hashlib
from fractions import Fraction

def main():
    # Routing k_soft < N tokens to expensive softmax (c_soft) and (N - k_soft) to cheap linear (c_lin < c_soft)
    # strictly cuts total cost below all-softmax N * c_soft!
    cases = [(512, 64, 4, 32), (1024, 128, 2, 24), (256, 32, 3, 20)]
    for N, k_s, c_l, c_s in cases:
        hyb = k_s * c_s + (N - k_s) * c_l
        full = N * c_s
        assert hyb < full and hyb + (N - k_s) * (c_s - c_l) == full
    r = Fraction(64 * 32 + 448 * 4, 512 * 32)
    line = f"not_all_softmax cases={len(cases)} cost_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
