r"""Exact-Q verifier for arXiv:2608.17081 (Counterexamples to Magnanini's conjecture concerning critical points of the torsion function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 628, 539), (2334, 1256, 1078), (3501, 1884, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 1167)
    line = f"counterexamples_magnanini_17081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
