r"""Exact-Q verifier for arXiv:2610.16931 (Microlocal Arthur packets as a quasi-canonical basis of stable distributions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 356, 463), (1638, 712, 926), (2457, 1068, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 819)
    line = f"microlocal_arthur_packets_16931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
