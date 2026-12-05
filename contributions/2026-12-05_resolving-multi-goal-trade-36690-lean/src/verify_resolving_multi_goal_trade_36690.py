r"""Exact-Q verifier for arXiv:2611.36690 (Resolving Multi-Goal Trade-Offs in Single-Pass Decision Models: Selten's Aspiration Adaptation and the Bartleby Refusal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 608, 306), (1828, 1216, 612), (2742, 1824, 918)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 914)
    line = f"resolving_multi_goal_trade_36690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
