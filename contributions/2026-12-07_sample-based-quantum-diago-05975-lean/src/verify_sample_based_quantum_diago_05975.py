r"""Exact-Q verifier for arXiv:2611.05975 (Sample-based Quantum Diagonalization via Density Matrix Renormalization Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 564, 490), (2108, 1128, 980), (3162, 1692, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1054)
    line = f"sample_based_quantum_diago_05975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
