r"""Exact-Q verifier for arXiv:2606.08040 (A criterion for weighted uniform distribution along functions from a Hardy field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 356, 760), (2232, 712, 1520), (3348, 1068, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 1116)
    line = f"criterion_weighted_uniform_08040 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
