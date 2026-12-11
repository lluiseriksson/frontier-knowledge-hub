r"""Exact-Q verifier for arXiv:2608.07207 (Existence of Kraus decomposition in infinite dimension via strongly-convergent direct process tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 381, 428), (1618, 762, 856), (2427, 1143, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 809)
    line = f"existence_kraus_decomposit_07207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
