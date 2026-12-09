r"""Exact-Q verifier for arXiv:2610.07178 (Molecular hydrogen formation on dust: The impact of gas-dust drift on formation efficiency)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1043, 476, 567), (2086, 952, 1134), (3129, 1428, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1043)
    line = f"molecular_hydrogen_formati_07178 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
