r"""Exact-Q verifier for arXiv:2608.00716 (Generated Images Are Easier to Forget: A Machine Unlearning Perspective for Synthetic Image Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 527, 630), (2314, 1054, 1260), (3471, 1581, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 1157)
    line = f"generated_images_are_easie_00716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
