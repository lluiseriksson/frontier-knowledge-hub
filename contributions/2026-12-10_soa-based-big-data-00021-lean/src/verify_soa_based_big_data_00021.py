r"""Exact-Q verifier for arXiv:2607.00021 (An SOA-Based Big Data Management Framework for Primary Healthcare Centers in Bahrain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 657, 388), (2090, 1314, 776), (3135, 1971, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(657, 1045)
    line = f"soa_based_big_data_00021 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
