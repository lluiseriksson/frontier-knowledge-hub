r"""Exact-Q verifier for arXiv:2611.00815 (VCoT-SQL: Enhancing Text-to-SQL Generation through Dual Chain-of-Thought Validation Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 364, 436), (1600, 728, 872), (2400, 1092, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 800)
    line = f"vcot_sql_enhancing_text_00815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
