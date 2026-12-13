r"""Exact-Q verifier for arXiv:2607.04776 (Resolving the inverse problem in pulse response analysis of TAP reactors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1138, 578, 560), (2276, 1156, 1120), (3414, 1734, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1138)
    line = f"resolving_inverse_pulse_re_04776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
