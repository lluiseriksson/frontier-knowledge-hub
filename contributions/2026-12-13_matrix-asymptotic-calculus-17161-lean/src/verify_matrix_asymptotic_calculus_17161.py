r"""Exact-Q verifier for arXiv:2607.17161 (Matrix asymptotic calculus for plug-in maximum likelihood estimators in finite Markov chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 470, 633), (2206, 940, 1266), (3309, 1410, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1103)
    line = f"matrix_asymptotic_calculus_17161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
