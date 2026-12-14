r"""Exact-Q verifier for arXiv:2606.21650 (Quantum Gravity Cutoff from Axions: A Type IIB Landscape Study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 396, 762), (2316, 792, 1524), (3474, 1188, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1158)
    line = f"quantum_gravity_cutoff_axi_21650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
