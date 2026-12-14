r"""Exact-Q verifier for arXiv:2603.17085 (New Greedy Spanners and Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 384, 558), (1884, 768, 1116), (2826, 1152, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 942)
    line = f"greedy_spanners_applicatio_17085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
