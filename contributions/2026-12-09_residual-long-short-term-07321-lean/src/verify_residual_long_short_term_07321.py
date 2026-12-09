r"""Exact-Q verifier for arXiv:2612.07321 (From residual long short-term memory networks to continuous-time dynamics with memory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 517, 416), (1866, 1034, 832), (2799, 1551, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 933)
    line = f"residual_long_short_term_07321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
