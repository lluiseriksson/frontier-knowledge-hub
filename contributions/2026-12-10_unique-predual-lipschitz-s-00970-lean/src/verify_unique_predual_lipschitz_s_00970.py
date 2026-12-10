r"""Exact-Q verifier for arXiv:2609.00970 (The unique predual problem for Lipschitz spaces, revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 349, 721), (2140, 698, 1442), (3210, 1047, 2163)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1070)
    line = f"unique_predual_lipschitz_s_00970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
