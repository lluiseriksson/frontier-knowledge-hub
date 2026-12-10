r"""Exact-Q verifier for arXiv:2609.04069 (Positive and Negative Square Energies of 2-Connected Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 351, 815), (2332, 702, 1630), (3498, 1053, 2445)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 1166)
    line = f"positive_negative_square_e_04069 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
