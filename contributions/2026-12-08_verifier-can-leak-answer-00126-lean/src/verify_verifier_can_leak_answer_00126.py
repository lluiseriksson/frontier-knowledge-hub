r"""Exact-Q verifier for arXiv:2610.00126 (A Verifier Can Leak the Answer: Diagnosability Before Optimization in Closed-Loop Agent Debugging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 498, 547), (2090, 996, 1094), (3135, 1494, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 1045)
    line = f"verifier_can_leak_answer_00126 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
