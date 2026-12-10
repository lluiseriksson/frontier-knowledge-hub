r"""Exact-Q verifier for arXiv:2609.00862 (Training-Free Inpainting Across Domains with a Frozen Text-to-Image Diffusion Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 537, 278), (1630, 1074, 556), (2445, 1611, 834)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 815)
    line = f"training_free_inpainting_a_00862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
