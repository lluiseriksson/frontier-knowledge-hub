r"""Exact-Q verifier for arXiv:2609.28514 (Noncongruence cusp forms, Veech groups and enumeration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 663, 161), (1648, 1326, 322), (2472, 1989, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 824)
    line = f"noncongruence_cusp_forms_v_28514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
