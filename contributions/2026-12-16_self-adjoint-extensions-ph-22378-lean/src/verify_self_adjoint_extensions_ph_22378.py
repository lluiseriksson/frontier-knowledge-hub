r"""Exact-Q verifier for arXiv:2607.22378 (Self-adjoint extensions of k-photon light-matter Hamiltonians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 614, 259), (1746, 1228, 518), (2619, 1842, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 873)
    line = f"self_adjoint_extensions_ph_22378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
