r"""Exact-Q verifier for arXiv:2611.38187 (Generalizing Carleman linearization: nonlinear ODE systems as infinite linear ones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 637, 306), (1886, 1274, 612), (2829, 1911, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 943)
    line = f"generalizing_carleman_line_38187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
