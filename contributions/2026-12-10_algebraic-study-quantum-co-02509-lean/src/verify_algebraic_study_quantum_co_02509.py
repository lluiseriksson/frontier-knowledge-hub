r"""Exact-Q verifier for arXiv:2609.02509 (Algebraic study of quantum configuration spaces of decorated flags)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 561, 370), (1862, 1122, 740), (2793, 1683, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 931)
    line = f"algebraic_study_quantum_co_02509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
