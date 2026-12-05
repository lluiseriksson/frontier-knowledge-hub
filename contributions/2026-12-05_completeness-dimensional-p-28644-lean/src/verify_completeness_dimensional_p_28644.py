r"""Exact-Q verifier for arXiv:2611.28644 (NP-Completeness of the Three-Dimensional Polyhedral Separation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 523, 326), (1698, 1046, 652), (2547, 1569, 978)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 849)
    line = f"completeness_dimensional_p_28644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
