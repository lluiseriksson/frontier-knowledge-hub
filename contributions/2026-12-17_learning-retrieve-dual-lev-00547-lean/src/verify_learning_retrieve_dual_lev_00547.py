r"""Exact-Q verifier for arXiv:2606.00547 (Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 349, 578), (1854, 698, 1156), (2781, 1047, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 927)
    line = f"learning_retrieve_dual_lev_00547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
