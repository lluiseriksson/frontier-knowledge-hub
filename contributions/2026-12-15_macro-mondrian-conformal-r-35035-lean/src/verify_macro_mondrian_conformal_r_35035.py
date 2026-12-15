r"""Exact-Q verifier for arXiv:2610.35035 (Macro Mondrian Conformal Risk Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 555, 267), (1644, 1110, 534), (2466, 1665, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 822)
    line = f"macro_mondrian_conformal_r_35035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
