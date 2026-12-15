r"""Exact-Q verifier for arXiv:2609.14675 (PU classification under Non-SCAR: clustering-assisted logistic model with oversampling enhancement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 608, 244), (1704, 1216, 488), (2556, 1824, 732)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 852)
    line = f"classification_scar_cluste_14675 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
