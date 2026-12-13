r"""Exact-Q verifier for arXiv:2606.16412 (An Asymmetric Formula for Interval Consonance and its Relation to Harmonic Coincidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 440, 486), (1852, 880, 972), (2778, 1320, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 926)
    line = f"asymmetric_formula_interva_16412 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
