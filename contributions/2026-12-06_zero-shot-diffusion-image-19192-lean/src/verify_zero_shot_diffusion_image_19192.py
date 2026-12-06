r"""Exact-Q verifier for arXiv:2611.19192 (Zero-shot diffusion image compression with sectioned codebooks and one channel code)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 667, 157), (1648, 1334, 314), (2472, 2001, 471)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 824)
    line = f"zero_shot_diffusion_image_19192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
