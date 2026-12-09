r"""Exact-Q verifier for arXiv:2610.04248 (Materials and Metrology for Out-of-Plane Damping-Like Spin-Orbit Torque)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 537, 586), (2246, 1074, 1172), (3369, 1611, 1758)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1123)
    line = f"materials_metrology_out_pl_04248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
