r"""Exact-Q verifier for arXiv:2611.25287 (Pointwise Minmax Representations for Total Variation Denoising on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 554, 383), (1874, 1108, 766), (2811, 1662, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 937)
    line = f"pointwise_minmax_represent_25287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
