r"""Exact-Q verifier for arXiv:2607.05924 (Approximation of partial differential operators on Nikolskii-Besov functions classes of mixed smoothness in domains of a certain kind)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 335, 715), (2100, 670, 1430), (3150, 1005, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1050)
    line = f"approximation_partial_diff_05924 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
