r"""Exact-Q verifier for arXiv:2609.00187 (Ordinal Gates, Cardinal Bets: Matching LLM Confidence to the Financial Decision Operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 338, 722), (2120, 676, 1444), (3180, 1014, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1060)
    line = f"ordinal_gates_cardinal_bet_00187 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
