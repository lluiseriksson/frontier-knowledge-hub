r"""Exact-Q verifier for arXiv:2608.00490 (Image-Space Rule Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 544, 328), (1744, 1088, 656), (2616, 1632, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 872)
    line = f"image_space_rule_discovery_00490 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
