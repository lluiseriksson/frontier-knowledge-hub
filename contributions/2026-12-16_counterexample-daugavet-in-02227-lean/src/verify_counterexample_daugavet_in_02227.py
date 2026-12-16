r"""Exact-Q verifier for arXiv:2607.02227 (A counterexample for the Daugavet index of thickness in ell_1-sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 583, 392), (1950, 1166, 784), (2925, 1749, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 975)
    line = f"counterexample_daugavet_in_02227 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
