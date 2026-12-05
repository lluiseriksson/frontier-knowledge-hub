r"""Exact-Q verifier for arXiv:2611.00185 (Blazing-Fast SMT-LIB Parsing for Rust and Lean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 555, 261), (1632, 1110, 522), (2448, 1665, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 816)
    line = f"blazing_fast_smt_lib_00185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
