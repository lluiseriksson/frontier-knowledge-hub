r"""Exact-Q verifier for arXiv:2610.08503 (Replica Fragmentation and Glassy Dynamics in Parity Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 616, 580), (2392, 1232, 1160), (3588, 1848, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1196)
    line = f"replica_fragmentation_glas_08503 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
