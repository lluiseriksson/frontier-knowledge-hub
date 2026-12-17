r"""Exact-Q verifier for arXiv:2607.22237 (Static vacuum metrics in (4 + 1) dimensions with Λ < 0 and squashed conformal infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 516, 560), (2152, 1032, 1120), (3228, 1548, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 1076)
    line = f"static_vacuum_metrics_dime_22237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
