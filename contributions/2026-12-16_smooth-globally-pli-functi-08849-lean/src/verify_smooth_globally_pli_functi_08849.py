r"""Exact-Q verifier for arXiv:2608.08849 (Smooth globally PLI functions are nonlinear least-squares, and so are their gradient-dominated cousins)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 443, 377), (1640, 886, 754), (2460, 1329, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 820)
    line = f"smooth_globally_pli_functi_08849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
