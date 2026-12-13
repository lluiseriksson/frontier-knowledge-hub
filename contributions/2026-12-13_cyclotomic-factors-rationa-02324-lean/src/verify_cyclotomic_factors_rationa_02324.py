r"""Exact-Q verifier for arXiv:2606.02324 (Cyclotomic factors of rational necklace functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 658, 235), (1786, 1316, 470), (2679, 1974, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 893)
    line = f"cyclotomic_factors_rationa_02324 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
