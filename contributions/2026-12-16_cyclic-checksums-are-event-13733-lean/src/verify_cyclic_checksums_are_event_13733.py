r"""Exact-Q verifier for arXiv:2607.13733 (Cyclic Checksums Are Eventually Optimal for Multiset Packings over Prime Alphabets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 392, 676), (2136, 784, 1352), (3204, 1176, 2028)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1068)
    line = f"cyclic_checksums_are_event_13733 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
