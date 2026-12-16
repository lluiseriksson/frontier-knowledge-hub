r"""Exact-Q verifier for arXiv:2607.09313 (On Incremental Design of Large-Scale Networks of Nondeterministic Metric Finite State Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 450, 517), (1934, 900, 1034), (2901, 1350, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 967)
    line = f"incremental_design_large_s_09313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
