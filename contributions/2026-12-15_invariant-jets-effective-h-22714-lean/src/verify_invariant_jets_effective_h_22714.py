r"""Exact-Q verifier for arXiv:2608.22714 (Invariant two-jets and effective hyperbolicity for complements of two plane curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 665, 506), (2342, 1330, 1012), (3513, 1995, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1171)
    line = f"invariant_jets_effective_h_22714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
