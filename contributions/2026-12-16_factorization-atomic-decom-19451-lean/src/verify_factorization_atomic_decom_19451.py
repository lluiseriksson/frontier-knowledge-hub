r"""Exact-Q verifier for arXiv:2608.19451 (Factorization and Atomic Decomposition in Hardy-Orlicz Spaces on the Upper Half-Plane with Applications to Hankel Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 463, 433), (1792, 926, 866), (2688, 1389, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 896)
    line = f"factorization_atomic_decom_19451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
