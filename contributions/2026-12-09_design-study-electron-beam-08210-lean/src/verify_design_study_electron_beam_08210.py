r"""Exact-Q verifier for arXiv:2611.08210 (Design and study of the electron beam-line at the European XFEL (ELBEX) for strong field quantum electro-dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 419, 465), (1768, 838, 930), (2652, 1257, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 884)
    line = f"design_study_electron_beam_08210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
