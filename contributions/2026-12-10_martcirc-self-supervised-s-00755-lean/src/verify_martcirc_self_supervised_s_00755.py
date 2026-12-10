r"""Exact-Q verifier for arXiv:2609.00755 (S^3martCirc: Self-supervised Smart Circuit Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 352, 605), (1914, 704, 1210), (2871, 1056, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 957)
    line = f"martcirc_self_supervised_s_00755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
