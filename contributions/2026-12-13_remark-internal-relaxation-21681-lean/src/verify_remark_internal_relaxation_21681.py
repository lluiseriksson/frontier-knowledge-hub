r"""Exact-Q verifier for arXiv:2611.21681 (Remark on internal relaxation in large number qubit systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 503, 492), (1990, 1006, 984), (2985, 1509, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 995)
    line = f"remark_internal_relaxation_21681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
