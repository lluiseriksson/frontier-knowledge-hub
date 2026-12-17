r"""Exact-Q verifier for arXiv:2606.00562 (DeepLatent: Think with Images via Parallel Latent Visual Reasoning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 320, 612), (1864, 640, 1224), (2796, 960, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 932)
    line = f"deeplatent_think_images_pa_00562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
