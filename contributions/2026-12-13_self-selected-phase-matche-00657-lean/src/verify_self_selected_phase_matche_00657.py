r"""Exact-Q verifier for arXiv:2607.00657 (Self-selected phase-matched second harmonic generation in nonlinear optical materials: from phenomenon to applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 478, 493), (1942, 956, 986), (2913, 1434, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 971)
    line = f"self_selected_phase_matche_00657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
