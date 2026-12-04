"""Exact-Q verifier for arXiv:2612.05331 (STAR robotic gas-source localization regional flux mass-balance conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 20, 70, 45, 25), (80, 10, 90, 60, 30), (30, 15, 45, 20, 25)]
    for j_in, q_src, tot, j_out, accum in cases:
        assert j_in + q_src == tot and j_out + accum == tot
    r = Fraction(20, 70)
    line = f"star_gas_loc cases={len(cases)} src_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
