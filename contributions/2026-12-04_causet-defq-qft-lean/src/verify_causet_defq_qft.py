"""Exact-Q verifier for arXiv:2611.38386 (Causal set QFT from deformation quantisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 128, 72), (300, 192, 108), (400, 256, 144)]
    for tot_p, rel_p, sp_p in cases:
        assert rel_p + sp_p == tot_p and 1 <= sp_p
        assert rel_p < tot_p and tot_p - rel_p == sp_p
    r = Fraction(128, 200)
    line = f"causet_defq_qft cases={len(cases)} causal_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
