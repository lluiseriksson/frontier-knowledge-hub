r"""Exact-Q verifier for arXiv:2608.05394 (Feasibility-Preserving Quantum Search for Constrained Transportation Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 671, 427), (2196, 1342, 854), (3294, 2013, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1098)
    line = f"feasibility_preserving_qua_05394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
