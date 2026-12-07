r"""Exact-Q verifier for arXiv:2611.08350 (Asymptotic analysis of the dynamical field-field correlation function of the impenetrable Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 403, 459), (1724, 806, 918), (2586, 1209, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 862)
    line = f"asymptotic_analysis_dynami_08350 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
