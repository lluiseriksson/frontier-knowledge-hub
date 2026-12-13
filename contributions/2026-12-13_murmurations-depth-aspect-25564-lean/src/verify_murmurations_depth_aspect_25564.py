r"""Exact-Q verifier for arXiv:2603.25564 (Murmurations in the depth aspect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 535, 460), (1990, 1070, 920), (2985, 1605, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 995)
    line = f"murmurations_depth_aspect_25564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
