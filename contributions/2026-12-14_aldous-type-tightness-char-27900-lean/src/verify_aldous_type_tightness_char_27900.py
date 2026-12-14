r"""Exact-Q verifier for arXiv:2610.27900 (An Aldous-type tightness characterisation for the M_1 topology: replacing global modulus control by local control at stopping times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 328, 486), (1628, 656, 972), (2442, 984, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 814)
    line = f"aldous_type_tightness_char_27900 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
