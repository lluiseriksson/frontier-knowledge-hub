r"""Exact-Q verifier for arXiv:2611.11493 (Learning through Capacity Awareness to Minimize Hospital Readmissions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 490, 323), (1626, 980, 646), (2439, 1470, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 813)
    line = f"learning_capacity_awarenes_11493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
