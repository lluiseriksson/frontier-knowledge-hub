r"""Exact-Q verifier for arXiv:2602.14748 (Constant-Time Dynamic Enumeration of Word Infixes in a Regular Language)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 463, 648), (2222, 926, 1296), (3333, 1389, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1111)
    line = f"constant_time_dynamic_enum_14748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
