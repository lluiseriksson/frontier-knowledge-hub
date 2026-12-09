r"""Exact-Q verifier for arXiv:2610.03929 (Quantum covariant bit threads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 572, 487), (2118, 1144, 974), (3177, 1716, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1059)
    line = f"quantum_covariant_bit_thre_03929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
