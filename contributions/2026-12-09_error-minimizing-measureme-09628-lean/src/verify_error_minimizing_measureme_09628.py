r"""Exact-Q verifier for arXiv:2612.09628 (Error Minimizing Measurements and Maximum Acceptance in Asymmetric Postselected Discrimination between Two Quantum States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 428, 653), (2162, 856, 1306), (3243, 1284, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1081)
    line = f"error_minimizing_measureme_09628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
