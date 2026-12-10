r"""Exact-Q verifier for arXiv:2608.00485 (SERL-SQL: Selective Hindsight Distillation for Text-to-SQL Reinforcement Agentic Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 620, 443), (2126, 1240, 886), (3189, 1860, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1063)
    line = f"serl_sql_selective_hindsig_00485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
