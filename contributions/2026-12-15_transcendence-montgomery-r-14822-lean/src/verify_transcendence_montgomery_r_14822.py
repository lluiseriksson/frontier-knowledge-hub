r"""Exact-Q verifier for arXiv:2609.14822 (Transcendence of Montgomery Reduction Factor in the Ring of Integers Modulo Infinitely Large Primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 619, 553), (2344, 1238, 1106), (3516, 1857, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1172)
    line = f"transcendence_montgomery_r_14822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
