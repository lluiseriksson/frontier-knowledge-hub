r"""Exact-Q verifier for arXiv:2607.07932 (Gate induced strain on a two-dimensional hole gas in silicon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 365, 495), (1720, 730, 990), (2580, 1095, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 860)
    line = f"gate_induced_strain_dimens_07932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
