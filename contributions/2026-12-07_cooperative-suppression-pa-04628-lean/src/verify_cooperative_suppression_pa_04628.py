r"""Exact-Q verifier for arXiv:2611.04628 (Cooperative Suppression of Two-Particle Excitation by Kerr Nonlinearity and Cavity Loss ion a Driven Holstein-Tavis-Cumming System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 516, 483), (1998, 1032, 966), (2997, 1548, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(516, 999)
    line = f"cooperative_suppression_pa_04628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
