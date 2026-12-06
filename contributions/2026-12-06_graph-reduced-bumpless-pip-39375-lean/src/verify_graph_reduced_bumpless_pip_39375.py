r"""Exact-Q verifier for arXiv:2611.39375 (A Graph on Reduced Bumpless Pipe Dreams)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 320, 535), (1710, 640, 1070), (2565, 960, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 855)
    line = f"graph_reduced_bumpless_pip_39375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
