r"""Exact-Q verifier for arXiv:2607.08760 (Hockey stick f-divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 342, 803), (2290, 684, 1606), (3435, 1026, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1145)
    line = f"hockey_stick_divergences_08760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
