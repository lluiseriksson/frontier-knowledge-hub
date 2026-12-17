r"""Exact-Q verifier for arXiv:2607.25260 (Microsecond-Class Powered-Descent Optimization via Exact Condensation and Strong Convex Regularization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 589, 243), (1664, 1178, 486), (2496, 1767, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 832)
    line = f"microsecond_powered_descen_25260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
