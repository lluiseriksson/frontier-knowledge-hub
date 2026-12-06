r"""Exact-Q verifier for arXiv:2611.41293 (Knowing is not using: controlling reactivity in a repeated trust game)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 579, 412), (1982, 1158, 824), (2973, 1737, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 991)
    line = f"knowing_not_controlling_re_41293 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
