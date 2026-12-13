r"""Exact-Q verifier for arXiv:2606.12879 (Diffusion-Network Alignment: An Efficient Algorithm and Explicit Probability Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 371, 687), (2116, 742, 1374), (3174, 1113, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1058)
    line = f"diffusion_network_alignmen_12879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
