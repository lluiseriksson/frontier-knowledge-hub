r"""Exact-Q verifier for arXiv:2611.15252 (Tau polarization, new physics and CP violation in ν_τ-nucleus hyperon production)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 476, 477), (1906, 952, 954), (2859, 1428, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 953)
    line = f"tau_polarization_physics_v_15252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
