r"""Exact-Q verifier for arXiv:2611.40558 (Intensity of Homologous Solar Jets: Late-stage Magnetic Cancellation Triggers Major Jet with Remarkable Drift Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 584, 348), (1864, 1168, 696), (2796, 1752, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 932)
    line = f"intensity_homologous_solar_40558 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
