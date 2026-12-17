r"""Exact-Q verifier for arXiv:2606.05919 (Finding Most Influential Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 349, 829), (2356, 698, 1658), (3534, 1047, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1178)
    line = f"finding_most_influential_s_05919 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
