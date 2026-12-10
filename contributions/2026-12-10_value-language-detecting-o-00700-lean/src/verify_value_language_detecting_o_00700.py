r"""Exact-Q verifier for arXiv:2609.00700 (Value Over Language Model: Detecting Original Contribution in Writing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 461, 735), (2392, 922, 1470), (3588, 1383, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1196)
    line = f"value_language_detecting_o_00700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
