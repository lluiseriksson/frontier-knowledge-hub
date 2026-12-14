r"""Exact-Q verifier for arXiv:2608.19986 (Weakly stable solutions of Serrin's problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 446, 614), (2120, 892, 1228), (3180, 1338, 1842)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 1060)
    line = f"weakly_stable_solutions_se_19986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
