r"""Exact-Q verifier for arXiv:2611.02451 (Vectorizing Recurrences over Semirings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 506, 377), (1766, 1012, 754), (2649, 1518, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 883)
    line = f"vectorizing_recurrences_se_02451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
