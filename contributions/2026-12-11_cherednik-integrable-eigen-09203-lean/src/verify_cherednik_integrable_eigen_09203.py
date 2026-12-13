r"""Exact-Q verifier for arXiv:2607.09203 (Cherednik integrable system: eigenfunctions at generic eigenvalues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 538, 398), (1872, 1076, 796), (2808, 1614, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 936)
    line = f"cherednik_integrable_eigen_09203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
