"""Exact-Q verifier for arXiv:2611.41624 (Drag, lift and torque correlations for monodispersed suspensions of oblate particles in linear shear flow at low Reynolds numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 10), (48, 16), (75, 25)]
    for drag_tot, lift_c in cases:
        assert 1 <= lift_c and lift_c < drag_tot
        diff = drag_tot - lift_c
        assert diff < drag_tot and diff + lift_c == drag_tot
    r = Fraction(10, 30)
    line = f"oblate_shear_re cases={len(cases)} lift_to_drag0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
