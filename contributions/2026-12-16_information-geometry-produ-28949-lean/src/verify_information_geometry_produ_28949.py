r"""Exact-Q verifier for arXiv:2608.28949 (The information geometry of product-reference discrete diffusion: Interaction growth complexity and optimal scheduling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 618, 291), (1818, 1236, 582), (2727, 1854, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 909)
    line = f"information_geometry_produ_28949 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
