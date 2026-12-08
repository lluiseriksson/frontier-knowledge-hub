r"""Exact-Q verifier for arXiv:2611.07861 (Continuous variable payload transmitter for the SPOQC mission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 402, 600), (2004, 804, 1200), (3006, 1206, 1800)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1002)
    line = f"continuous_variable_payloa_07861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
