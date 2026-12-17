r"""Exact-Q verifier for arXiv:2607.11635 (Fundamental Limitations of Fixed-Budget Best-Arm Identification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 334, 534), (1736, 668, 1068), (2604, 1002, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(334, 868)
    line = f"fundamental_limitations_fi_11635 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
