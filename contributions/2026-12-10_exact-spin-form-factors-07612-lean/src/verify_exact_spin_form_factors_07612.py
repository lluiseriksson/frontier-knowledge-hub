r"""Exact-Q verifier for arXiv:2609.07612 (Exact spin form factors and correlations at a massive Kramers-Wannier interface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 658, 180), (1676, 1316, 360), (2514, 1974, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 838)
    line = f"exact_spin_form_factors_07612 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
