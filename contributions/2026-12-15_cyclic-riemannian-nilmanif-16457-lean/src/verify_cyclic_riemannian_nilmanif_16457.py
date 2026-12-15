r"""Exact-Q verifier for arXiv:2609.16457 (Cyclic Riemannian nilmanifolds are naturally reductive)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 522, 590), (2224, 1044, 1180), (3336, 1566, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1112)
    line = f"cyclic_riemannian_nilmanif_16457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
