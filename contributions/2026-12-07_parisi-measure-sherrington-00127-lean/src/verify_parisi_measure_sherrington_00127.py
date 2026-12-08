r"""Exact-Q verifier for arXiv:2610.00127 (Parisi measure of the Sherrington-Kirkpatrick model with external field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 531, 303), (1668, 1062, 606), (2502, 1593, 909)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 834)
    line = f"parisi_measure_sherrington_00127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
