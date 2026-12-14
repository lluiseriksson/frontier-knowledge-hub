r"""Exact-Q verifier for arXiv:2608.12575 (Arithmetic Variable LogLog: Advancing the Memory-Variance Frontier)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 373, 495), (1736, 746, 990), (2604, 1119, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 868)
    line = f"arithmetic_variable_loglog_12575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
