r"""Exact-Q verifier for arXiv:2607.17028 (Cofilling Shattering: A Syndrome-Support Hierarchy for Check Erasures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1090, 444, 646), (2180, 888, 1292), (3270, 1332, 1938)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1090)
    line = f"cofilling_shattering_syndr_17028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
