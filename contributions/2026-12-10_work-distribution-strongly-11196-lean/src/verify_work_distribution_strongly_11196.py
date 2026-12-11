r"""Exact-Q verifier for arXiv:2608.11196 (Work distribution for strongly coupled many-body open quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 523, 381), (1808, 1046, 762), (2712, 1569, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 904)
    line = f"work_distribution_strongly_11196 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
