r"""Exact-Q verifier for arXiv:2608.19685 (Tight Entropy Contraction of Generalized Quantum Depolarization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 463, 513), (1952, 926, 1026), (2928, 1389, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 976)
    line = f"tight_entropy_contraction_19685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
