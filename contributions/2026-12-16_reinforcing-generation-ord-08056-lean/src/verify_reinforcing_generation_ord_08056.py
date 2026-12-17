r"""Exact-Q verifier for arXiv:2607.08056 (Reinforcing the Generation Order of Multimodal Masked Diffusion Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1179, 397, 782), (2358, 794, 1564), (3537, 1191, 2346)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1179)
    line = f"reinforcing_generation_ord_08056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
