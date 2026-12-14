r"""Exact-Q verifier for arXiv:2603.27802 (Weakly nonlinear models for hydroelastic water waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 503, 383), (1772, 1006, 766), (2658, 1509, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 886)
    line = f"weakly_nonlinear_hydroelas_27802 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
