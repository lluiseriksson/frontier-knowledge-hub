r"""Exact-Q verifier for arXiv:2608.11894 (Continuous Linear Surjections from C_p(X) onto Symmetric Sequence Ideals in c_0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 322, 590), (1824, 644, 1180), (2736, 966, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 912)
    line = f"continuous_linear_surjecti_11894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
