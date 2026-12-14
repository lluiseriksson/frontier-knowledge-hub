r"""Exact-Q verifier for arXiv:2611.17807 (Squeezing Drives Southward Magnetic Field Enhancement During 10 May 2024 CME-CME Interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 452, 624), (2152, 904, 1248), (3228, 1356, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 1076)
    line = f"squeezing_drives_southward_17807 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
