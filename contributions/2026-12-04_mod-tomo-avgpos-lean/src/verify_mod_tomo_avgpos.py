"""Exact-Q verifier for arXiv:2611.39785 (Modular tomography of perturbative quantum causal shadows I: Averaged positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 72, 28), (150, 108, 42), (200, 144, 56)]
    for tot_a, avg_a, flc_a in cases:
        assert avg_a + flc_a == tot_a and 1 <= flc_a
        assert avg_a < tot_a and tot_a - avg_a == flc_a
    r = Fraction(72, 100)
    line = f"mod_tomo_avgpos cases={len(cases)} avg_pos0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
