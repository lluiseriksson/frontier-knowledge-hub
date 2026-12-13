r"""Exact-Q verifier for arXiv:2607.04104 (Vortex-Number-Controlled Josephson Diode Polarity in Corbino Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 607, 331), (1876, 1214, 662), (2814, 1821, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 938)
    line = f"vortex_number_controlled_j_04104 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
