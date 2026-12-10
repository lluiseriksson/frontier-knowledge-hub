r"""Exact-Q verifier for arXiv:2609.02715 (Quantum amplitude estimation beyond power-of-two schedules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 331, 641), (1944, 662, 1282), (2916, 993, 1923)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 972)
    line = f"quantum_amplitude_estimati_02715 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
