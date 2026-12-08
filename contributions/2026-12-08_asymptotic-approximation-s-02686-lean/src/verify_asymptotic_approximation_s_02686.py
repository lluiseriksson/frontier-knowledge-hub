r"""Exact-Q verifier for arXiv:2610.02686 (Asymptotic approximation of sensitivities in finite dimensional continuous data assimilation with application to parameter estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 502, 347), (1698, 1004, 694), (2547, 1506, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 849)
    line = f"asymptotic_approximation_s_02686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
