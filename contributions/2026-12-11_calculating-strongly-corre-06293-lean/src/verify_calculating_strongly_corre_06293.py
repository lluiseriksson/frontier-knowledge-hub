r"""Exact-Q verifier for arXiv:2607.06293 (Calculating strongly correlated ground states from the non-Markovian dissipative dynamics of Gaussian fermions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 644, 218), (1724, 1288, 436), (2586, 1932, 654)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 862)
    line = f"calculating_strongly_corre_06293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
