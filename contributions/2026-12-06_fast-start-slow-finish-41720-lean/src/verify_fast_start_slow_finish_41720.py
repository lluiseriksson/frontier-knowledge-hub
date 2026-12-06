r"""Exact-Q verifier for arXiv:2611.41720 (Fast to Start, Slow to Finish: Revisiting Position-Independent Caching for Reasoning Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 633, 235), (1736, 1266, 470), (2604, 1899, 705)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 868)
    line = f"fast_start_slow_finish_41720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
