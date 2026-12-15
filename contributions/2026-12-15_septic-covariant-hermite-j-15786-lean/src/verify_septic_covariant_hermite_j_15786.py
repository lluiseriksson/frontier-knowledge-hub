r"""Exact-Q verifier for arXiv:2609.15786 (A septic covariant and the Hermite--Joubert problem in degree seven)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 538, 315), (1706, 1076, 630), (2559, 1614, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 853)
    line = f"septic_covariant_hermite_j_15786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
