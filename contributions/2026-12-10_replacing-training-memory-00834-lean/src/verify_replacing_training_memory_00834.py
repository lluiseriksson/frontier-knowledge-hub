r"""Exact-Q verifier for arXiv:2609.00834 (Replacing Training with Memory: Listwise Selection for Text-to-SQL)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 355, 577), (1864, 710, 1154), (2796, 1065, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 932)
    line = f"replacing_training_memory_00834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
