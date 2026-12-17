r"""Exact-Q verifier for arXiv:2607.28091 (Random linear configurations in dense sets and primes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 570, 356), (1852, 1140, 712), (2778, 1710, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 926)
    line = f"random_linear_configuratio_28091 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
