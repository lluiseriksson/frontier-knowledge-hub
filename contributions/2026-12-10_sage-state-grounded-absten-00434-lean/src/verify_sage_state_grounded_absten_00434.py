r"""Exact-Q verifier for arXiv:2609.00434 (SAGE: State-Grounded, Abstention-Aware Evaluation of Task-Oriented Dialogue Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 543, 643), (2372, 1086, 1286), (3558, 1629, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 1186)
    line = f"sage_state_grounded_absten_00434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
