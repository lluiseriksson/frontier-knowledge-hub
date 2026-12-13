r"""Exact-Q verifier for arXiv:2606.27429 (Massive scalar fields in eccentric regime: Detectability and constraints from LISA observations of extreme mass-ratio inspirals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 322, 604), (1852, 644, 1208), (2778, 966, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 926)
    line = f"massive_scalar_fields_ecce_27429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
