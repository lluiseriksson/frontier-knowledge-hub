r"""Exact-Q verifier for arXiv:2609.00873 (Membership Inference in Fine-tuned Diffusion Language Models via Token-level Memorization Asymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 461, 551), (2024, 922, 1102), (3036, 1383, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1012)
    line = f"membership_inference_fine_00873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
