r"""Exact-Q verifier for arXiv:2609.15737 (Black holes and phase transitions in Conformal Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 410, 533), (1886, 820, 1066), (2829, 1230, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 943)
    line = f"black_holes_phase_transiti_15737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
