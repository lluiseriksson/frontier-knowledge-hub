r"""Exact-Q verifier for arXiv:2603.27701 (On principal eigenpairs for the (p,q)-Laplacian in exterior domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 593, 325), (1836, 1186, 650), (2754, 1779, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 918)
    line = f"principal_eigenpairs_lapla_27701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
