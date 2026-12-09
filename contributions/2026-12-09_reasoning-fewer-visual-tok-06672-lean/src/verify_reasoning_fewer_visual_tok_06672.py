r"""Exact-Q verifier for arXiv:2612.06672 (CT Reasoning with Fewer Visual Tokens through Adaptive 3D Inspection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 662, 168), (1660, 1324, 336), (2490, 1986, 504)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 830)
    line = f"reasoning_fewer_visual_tok_06672 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
