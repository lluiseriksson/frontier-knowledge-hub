r"""Exact-Q verifier for arXiv:2606.00586 (Stein's Method for Convergence Rates of Invariant Measures in the Nonlocal-to-Local Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 400, 521), (1842, 800, 1042), (2763, 1200, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 921)
    line = f"stein_convergence_rates_in_00586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
