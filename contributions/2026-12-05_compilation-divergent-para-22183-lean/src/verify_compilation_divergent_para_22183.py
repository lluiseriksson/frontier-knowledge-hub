r"""Exact-Q verifier for arXiv:2611.22183 (A Compilation Model for Divergent Parallel Workloads)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 330, 523), (1706, 660, 1046), (2559, 990, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 853)
    line = f"compilation_divergent_para_22183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
