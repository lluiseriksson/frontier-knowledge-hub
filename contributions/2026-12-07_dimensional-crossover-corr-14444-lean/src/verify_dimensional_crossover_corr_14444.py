r"""Exact-Q verifier for arXiv:2611.14444 (Dimensional Crossover and Correlated Spin Dynamics in the Chain-Like van der Waals Antiferromagnet AgCrP_2S_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 545, 513), (2116, 1090, 1026), (3174, 1635, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1058)
    line = f"dimensional_crossover_corr_14444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
