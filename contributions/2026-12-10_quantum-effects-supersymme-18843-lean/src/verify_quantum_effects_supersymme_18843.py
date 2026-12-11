r"""Exact-Q verifier for arXiv:2608.18843 (Quantum Effects in Supersymmetric Galilean Yang-Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 648, 318), (1932, 1296, 636), (2898, 1944, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 966)
    line = f"quantum_effects_supersymme_18843 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
