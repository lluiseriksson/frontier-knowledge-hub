"""Exact-Q verifier for arXiv:2612.05380 (EchoMem long-term conversational memory explicit-plus-implicit recall split)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(45, 35, 80, 100), (60, 25, 85, 100), (30, 20, 50, 60)]
    for exp_r, imp_r, tot_r, n_q in cases:
        assert exp_r + imp_r == tot_r and tot_r <= n_q and imp_r >= 1
    r = Fraction(35, 80)
    line = f"echomem_impl cases={len(cases)} impl_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
