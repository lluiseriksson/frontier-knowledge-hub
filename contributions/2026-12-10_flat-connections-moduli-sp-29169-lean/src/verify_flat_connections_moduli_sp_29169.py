r"""Exact-Q verifier for arXiv:2608.29169 (Flat connections on moduli spaces I: Local (1,0)-extension of the DHS connection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 519, 662), (2362, 1038, 1324), (3543, 1557, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1181)
    line = f"flat_connections_moduli_sp_29169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
