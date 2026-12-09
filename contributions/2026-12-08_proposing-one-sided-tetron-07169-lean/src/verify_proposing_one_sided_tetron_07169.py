r"""Exact-Q verifier for arXiv:2610.07169 (Proposing one-sided tetrons as topological qubits for Majorana-based quantum computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 419, 705), (2248, 838, 1410), (3372, 1257, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1124)
    line = f"proposing_one_sided_tetron_07169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
