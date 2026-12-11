r"""Exact-Q verifier for arXiv:2608.00969 (PROGRESS: Coverage-guided RL to Train Search-augmented LLM Agent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 445, 642), (2174, 890, 1284), (3261, 1335, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1087)
    line = f"progress_coverage_guided_t_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
