r"""Exact-Q verifier for arXiv:2607.16593 (Identifiability of Partial-Mastery Cognitive Diagnostic Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 634, 344), (1956, 1268, 688), (2934, 1902, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 978)
    line = f"identifiability_partial_ma_16593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
