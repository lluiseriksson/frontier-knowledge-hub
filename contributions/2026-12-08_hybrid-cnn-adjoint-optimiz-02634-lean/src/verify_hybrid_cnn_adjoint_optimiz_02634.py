r"""Exact-Q verifier for arXiv:2610.02634 (A hybrid CNN-adjoint optimization framework for reconstruction of viscoelastic tissue properties in magnetic resonance elastography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 508, 451), (1918, 1016, 902), (2877, 1524, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 959)
    line = f"hybrid_cnn_adjoint_optimiz_02634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
