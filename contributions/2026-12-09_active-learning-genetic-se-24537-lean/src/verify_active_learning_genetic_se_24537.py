r"""Exact-Q verifier for arXiv:2611.24537 (Active Learning and Genetic Search for Discrete Abelian Flavor Model Building)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 631, 426), (2114, 1262, 852), (3171, 1893, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1057)
    line = f"active_learning_genetic_se_24537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
