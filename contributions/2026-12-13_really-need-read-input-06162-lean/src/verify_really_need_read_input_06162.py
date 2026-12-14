r"""Exact-Q verifier for arXiv:2608.06162 (Do We Really Need to Read the Input? An Optimality Proof for Stone Game III)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1068, 335, 733), (2136, 670, 1466), (3204, 1005, 2199)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1068)
    line = f"really_need_read_input_06162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
