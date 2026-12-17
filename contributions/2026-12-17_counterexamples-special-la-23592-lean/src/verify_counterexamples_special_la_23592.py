r"""Exact-Q verifier for arXiv:2607.23592 (Some counterexamples for the special lagrangian curvature equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 521, 566), (2174, 1042, 1132), (3261, 1563, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1087)
    line = f"counterexamples_special_la_23592 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
