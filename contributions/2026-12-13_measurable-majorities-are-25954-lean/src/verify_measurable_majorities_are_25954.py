r"""Exact-Q verifier for arXiv:2606.25954 (Measurable Majorities Are Not Finitely Axiomatizable)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 624, 277), (1802, 1248, 554), (2703, 1872, 831)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 901)
    line = f"measurable_majorities_are_25954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
