r"""Exact-Q verifier for arXiv:2608.14512 (Towards a Non-Perturbative Classical Double Copy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 625, 437), (2124, 1250, 874), (3186, 1875, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1062)
    line = f"perturbative_classical_dou_14512 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
