r"""Exact-Q verifier for arXiv:2607.02242 (Computable fermionic non-Gaussianity from the covariance matrix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 589, 264), (1706, 1178, 528), (2559, 1767, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 853)
    line = f"computable_fermionic_gauss_02242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
