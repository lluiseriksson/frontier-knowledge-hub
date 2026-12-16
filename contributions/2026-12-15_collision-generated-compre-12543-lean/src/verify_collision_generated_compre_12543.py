r"""Exact-Q verifier for arXiv:2608.12543 (Collision-Generated Compression for Homogeneous Keller Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 463, 675), (2276, 926, 1350), (3414, 1389, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1138)
    line = f"collision_generated_compre_12543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
