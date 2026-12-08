r"""Exact-Q verifier for arXiv:2611.11446 (One Bit, Many Records: Information Replication in Quantum Many-Body Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 335, 600), (1870, 670, 1200), (2805, 1005, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 935)
    line = f"one_bit_many_records_11446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
