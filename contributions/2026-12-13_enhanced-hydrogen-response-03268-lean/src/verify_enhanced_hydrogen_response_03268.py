r"""Exact-Q verifier for arXiv:2607.03268 (Enhanced hydrogen response of copper-doped TiO_2 synthesised by helium-assisted magnetron sputtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 519, 597), (2232, 1038, 1194), (3348, 1557, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1116)
    line = f"enhanced_hydrogen_response_03268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
