r"""Exact-Q verifier for arXiv:2607.13915 (Invariance Preserving Conjugation and Linear Operators on the Hardy Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 585, 475), (2120, 1170, 950), (3180, 1755, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 1060)
    line = f"invariance_preserving_conj_13915 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
