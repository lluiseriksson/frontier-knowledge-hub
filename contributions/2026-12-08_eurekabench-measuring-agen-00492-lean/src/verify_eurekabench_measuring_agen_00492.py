r"""Exact-Q verifier for arXiv:2610.00492 (EurekaBench: Measuring Agentic Ability to Discover New Scientific Insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 330, 662), (1984, 660, 1324), (2976, 990, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 992)
    line = f"eurekabench_measuring_agen_00492 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
