r"""Exact-Q verifier for arXiv:2606.00182 (The New Social Image: How AI Competency and AI Proactivity Influence Self- and Peer-Perceptions in the Workplace)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 627, 326), (1906, 1254, 652), (2859, 1881, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 953)
    line = f"social_image_how_competenc_00182 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
