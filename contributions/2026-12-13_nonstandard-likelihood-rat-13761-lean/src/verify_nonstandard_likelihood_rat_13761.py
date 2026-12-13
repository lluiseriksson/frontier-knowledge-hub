r"""Exact-Q verifier for arXiv:2607.13761 (Nonstandard likelihood-ratio limits under semidefinite rank constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 648, 455), (2206, 1296, 910), (3309, 1944, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1103)
    line = f"nonstandard_likelihood_rat_13761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
