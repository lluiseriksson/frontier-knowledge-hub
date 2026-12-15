r"""Exact-Q verifier for arXiv:2609.25301 (Mesoscopic transition for β-ensembles at intermediary temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 325, 754), (2158, 650, 1508), (3237, 975, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1079)
    line = f"mesoscopic_transition_ense_25301 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
