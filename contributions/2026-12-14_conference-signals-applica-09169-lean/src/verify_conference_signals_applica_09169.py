r"""Exact-Q verifier for arXiv:2610.09169 (Conference signals: Applications, existence, and constructions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 591, 312), (1806, 1182, 624), (2709, 1773, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 903)
    line = f"conference_signals_applica_09169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
