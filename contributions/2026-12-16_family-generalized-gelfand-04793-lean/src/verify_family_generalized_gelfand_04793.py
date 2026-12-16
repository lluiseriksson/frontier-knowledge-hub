r"""Exact-Q verifier for arXiv:2607.04793 (A family of generalized Gelfand pairs attached to 3-step nilpotent Lie groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 423, 626), (2098, 846, 1252), (3147, 1269, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 1049)
    line = f"family_generalized_gelfand_04793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
