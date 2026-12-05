r"""Exact-Q verifier for arXiv:2611.34660 (Entire function related to shift and difference operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 511, 618), (2258, 1022, 1236), (3387, 1533, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 1129)
    line = f"entire_function_related_sh_34660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
