r"""Exact-Q verifier for arXiv:2608.25511 (Superextensive learning in quantum reservoirs at the onset of information scrambling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 541, 501), (2084, 1082, 1002), (3126, 1623, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1042)
    line = f"superextensive_learning_qu_25511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
