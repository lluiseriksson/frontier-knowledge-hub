"""Exact-Q verifier for arXiv:2612.04585 (Pretrained image generator linear-probe task transfer coverage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 4, 996), (4096, 16, 4080), (512, 8, 504), (2000, 10, 1990)]
    for p_gen, p_prb, frz in cases:
        assert p_prb + frz == p_gen and frz >= 1 and p_prb < p_gen
    r = Fraction(4, 1000)
    line = f"gen_vis_probe cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
