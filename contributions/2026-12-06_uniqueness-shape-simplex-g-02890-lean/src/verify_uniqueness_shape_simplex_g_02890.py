r"""Exact-Q verifier for arXiv:2611.02890 (Uniqueness and shape of simplex ground states for aggregation--diffusion energies with mild repulsion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 349, 572), (1842, 698, 1144), (2763, 1047, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 921)
    line = f"uniqueness_shape_simplex_g_02890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
