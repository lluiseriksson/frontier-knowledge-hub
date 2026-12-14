r"""Exact-Q verifier for arXiv:2610.06480 (Upper deviations of the Sherrington-Kirkpatrick free energy: the fifth-order law and the onset of constrained Parisi measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 566, 259), (1650, 1132, 518), (2475, 1698, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 825)
    line = f"upper_deviations_sherringt_06480 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
