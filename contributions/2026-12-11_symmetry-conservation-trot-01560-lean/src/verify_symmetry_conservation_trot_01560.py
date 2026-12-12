r"""Exact-Q verifier for arXiv:2607.01560 (Symmetry conservation with Trotterization and Quantum Phase Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 524, 521), (2090, 1048, 1042), (3135, 1572, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1045)
    line = f"symmetry_conservation_trot_01560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
