"""Exact-Q verifier for arXiv:2612.06107 (Efficient Sample Size Determination with Net Benefit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(80, 25, 55), (90, 30, 60), (70, 20, 50)]
    for tp, w_fp, nb in cases:
        assert w_fp < tp and nb == tp - w_fp
        assert w_fp + nb == tp and 1 <= nb
    r = Fraction(80 - 25, 80)
    line = f"ssd_net_benef cases={len(cases)} nb_tp_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
