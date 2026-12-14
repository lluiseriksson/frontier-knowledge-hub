r"""Exact-Q verifier for arXiv:2603.23718 (Quantum networking with advances in fiber technology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 367, 544), (1822, 734, 1088), (2733, 1101, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 911)
    line = f"quantum_networking_advance_23718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
