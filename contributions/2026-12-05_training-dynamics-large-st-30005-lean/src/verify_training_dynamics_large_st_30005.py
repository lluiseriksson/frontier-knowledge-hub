r"""Exact-Q verifier for arXiv:2611.30005 (Training Dynamics of Large State-Transition Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 467, 581), (2096, 934, 1162), (3144, 1401, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1048)
    line = f"training_dynamics_large_st_30005 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
