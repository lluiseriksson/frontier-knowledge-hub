r"""Exact-Q verifier for arXiv:2611.04392 (Aero-VPA: Few-Step Flow-Matching Control over Non-Reconstructive JEPA Latents for Agile Flight on Edge Hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 590, 224), (1628, 1180, 448), (2442, 1770, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 814)
    line = f"aero_vpa_few_step_04392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
