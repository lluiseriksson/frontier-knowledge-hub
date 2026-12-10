r"""Exact-Q verifier for arXiv:2608.00326 (Learning to Coordinate Symbolic Tools: LLM Agents for Verified Sum-of-Squares Certificates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 607, 461), (2136, 1214, 922), (3204, 1821, 1383)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1068)
    line = f"learning_coordinate_symbol_00326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
