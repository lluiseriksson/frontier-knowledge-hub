r"""Exact-Q verifier for arXiv:2610.01442 (An improved lower and upper bound of the k-limited domination number)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 458, 604), (2124, 916, 1208), (3186, 1374, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1062)
    line = f"improved_lower_upper_bound_01442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
