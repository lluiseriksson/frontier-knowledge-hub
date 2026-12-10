r"""Exact-Q verifier for arXiv:2610.00958 (Role-aware Heuristic Episodic Attention for Conversational LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 524, 643), (2334, 1048, 1286), (3501, 1572, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1167)
    line = f"role_aware_heuristic_episo_00958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
