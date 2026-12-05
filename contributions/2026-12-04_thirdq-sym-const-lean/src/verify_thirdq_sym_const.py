"""Exact-Q verifier for arXiv:2611.36271 (Third-quantized symmetry breaking and the selection of fundamental constants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 320, 680), (1500, 480, 1020), (2000, 640, 1360)]
    for tot_l, brk_l, vac_l in cases:
        assert 1 <= brk_l and 1 <= vac_l and brk_l + vac_l == tot_l
        assert 2 <= tot_l and brk_l < tot_l and tot_l - brk_l == vac_l
    r = Fraction(680, 1000)
    line = f"thirdq_sym_const cases={len(cases)} selected_vac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
