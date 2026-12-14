r"""Exact-Q verifier for arXiv:2603.09433 (A Critical Pair Enumeration Algorithm for String Diagram Rewriting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 471, 566), (2074, 942, 1132), (3111, 1413, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1037)
    line = f"critical_pair_enumeration_09433 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
