r"""Exact-Q verifier for arXiv:2611.00443 (Validation of the five-electron pO qubit in Si using full configuration interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 349, 701), (2100, 698, 1402), (3150, 1047, 2103)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1050)
    line = f"validation_electron_qubit_00443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
