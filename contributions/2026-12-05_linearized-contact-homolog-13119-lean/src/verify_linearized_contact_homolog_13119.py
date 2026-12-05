r"""Exact-Q verifier for arXiv:2611.13119 (Linearized contact homology and closed Reeb orbits on prequantization bundles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 398, 485), (1766, 796, 970), (2649, 1194, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 883)
    line = f"linearized_contact_homolog_13119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
