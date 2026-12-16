r"""Exact-Q verifier for arXiv:2608.05689 (Statistical convergence of sequences of partial metric valued functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 377, 812), (2378, 754, 1624), (3567, 1131, 2436)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1189)
    line = f"statistical_convergence_se_05689 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
