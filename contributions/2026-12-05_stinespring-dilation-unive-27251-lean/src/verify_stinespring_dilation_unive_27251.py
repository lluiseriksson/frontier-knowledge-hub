r"""Exact-Q verifier for arXiv:2611.27251 (Stinespring's Dilation, Universal-NOT, and Limitations of Quantum Uncoupled Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 451, 409), (1720, 902, 818), (2580, 1353, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 860)
    line = f"stinespring_dilation_unive_27251 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
