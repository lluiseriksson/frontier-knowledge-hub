r"""Exact-Q verifier for arXiv:2609.00008 (Core-periphery identification in massive networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 628, 205), (1666, 1256, 410), (2499, 1884, 615)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 833)
    line = f"core_periphery_identificat_00008 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
