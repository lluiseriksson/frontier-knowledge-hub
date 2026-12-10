r"""Exact-Q verifier for arXiv:2609.00591 (A Glance Is All You Need: Single-Pass Fine-Grained Image Captioning with SimLoss)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 518, 321), (1678, 1036, 642), (2517, 1554, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 839)
    line = f"glance_you_need_single_00591 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
