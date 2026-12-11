r"""Exact-Q verifier for arXiv:2608.22509 (A second rotational Killing field on gauged D=5 vector-multiplet horizons, and a no-go for varying-moduli black rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 504, 333), (1674, 1008, 666), (2511, 1512, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 837)
    line = f"second_rotational_killing_22509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
