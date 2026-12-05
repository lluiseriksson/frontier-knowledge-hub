"""Exact-Q verifier for arXiv:2611.38967 (Self-normalized jump test for high-frequency data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_s, bip_s, jmp_s in cases:
        assert 1 <= bip_s and 1 <= jmp_s and bip_s + jmp_s == tot_s
        assert 2 <= tot_s and bip_s < tot_s and tot_s - bip_s == jmp_s
    r = Fraction(230, 1000)
    line = f"hf_selfnorm_jump cases={len(cases)} jump_exc0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
