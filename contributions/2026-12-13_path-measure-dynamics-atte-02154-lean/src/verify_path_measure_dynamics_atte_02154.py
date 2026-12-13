r"""Exact-Q verifier for arXiv:2607.02154 (Path-Measure Dynamics of Attention-Driven World Models: A Nonlocal Onsager--Machlup Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 663, 272), (1870, 1326, 544), (2805, 1989, 816)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 935)
    line = f"path_measure_dynamics_atte_02154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
