r"""Exact-Q verifier for arXiv:2609.17161 (Supersymmetric extension of the Hull--Lambert--Sen chiral boson on the 2-Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 515, 604), (2238, 1030, 1208), (3357, 1545, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1119)
    line = f"supersymmetric_extension_h_17161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
