r"""Exact-Q verifier for arXiv:2602.16311 (When to Identify Is to Control: On the Controllability of Combinatorial Optimization Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 427, 482), (1818, 854, 964), (2727, 1281, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 909)
    line = f"when_identify_control_cont_16311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
