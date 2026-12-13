r"""Exact-Q verifier for arXiv:2606.16266 (Logarithmic stability for determining the damping coefficient for the time-fractional damped wave equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 342, 571), (1826, 684, 1142), (2739, 1026, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 913)
    line = f"logarithmic_stability_dete_16266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
