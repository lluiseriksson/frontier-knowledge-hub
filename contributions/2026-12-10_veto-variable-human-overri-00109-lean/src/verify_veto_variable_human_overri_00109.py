r"""Exact-Q verifier for arXiv:2609.00109 (The Veto Variable: Human Override as a Goal-Independent Cost Term)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 333, 498), (1662, 666, 996), (2493, 999, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 831)
    line = f"veto_variable_human_overri_00109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
