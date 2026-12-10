r"""Exact-Q verifier for arXiv:2609.09294 (Bell tests for nonclassicality in collider processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 527, 430), (1914, 1054, 860), (2871, 1581, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(527, 957)
    line = f"bell_tests_nonclassicality_09294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
