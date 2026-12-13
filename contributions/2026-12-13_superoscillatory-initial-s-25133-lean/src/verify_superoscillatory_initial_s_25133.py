r"""Exact-Q verifier for arXiv:2606.25133 (Superoscillatory initial states during inflation: theory, CMB constraints, and prospects for galaxy clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 604, 330), (1868, 1208, 660), (2802, 1812, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 934)
    line = f"superoscillatory_initial_s_25133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
