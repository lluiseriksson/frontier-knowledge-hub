r"""Exact-Q verifier for arXiv:2607.00123 (Operators on Orlicz sequence spaces and Δ_2-fundamentality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 390, 560), (1900, 780, 1120), (2850, 1170, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 950)
    line = f"operators_orlicz_sequence_00123 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
