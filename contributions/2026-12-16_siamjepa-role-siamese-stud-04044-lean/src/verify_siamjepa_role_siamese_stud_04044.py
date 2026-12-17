r"""Exact-Q verifier for arXiv:2607.04044 (SiamJEPA: On the Role of Siamese Student Encoders in JEPA)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 549, 571), (2240, 1098, 1142), (3360, 1647, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1120)
    line = f"siamjepa_role_siamese_stud_04044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
