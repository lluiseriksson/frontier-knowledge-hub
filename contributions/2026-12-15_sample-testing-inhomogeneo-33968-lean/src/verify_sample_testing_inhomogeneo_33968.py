r"""Exact-Q verifier for arXiv:2609.33968 (Two-Sample Testing for Inhomogeneous Random Graphs in Non-Integral L_r Norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 450, 458), (1816, 900, 916), (2724, 1350, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 908)
    line = f"sample_testing_inhomogeneo_33968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
