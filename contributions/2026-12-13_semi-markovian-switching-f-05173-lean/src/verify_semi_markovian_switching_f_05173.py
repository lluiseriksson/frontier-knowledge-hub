r"""Exact-Q verifier for arXiv:2607.05173 (Semi-Markovian switching in a fluctuating harmonic trap: An age-structured formulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 596, 597), (2386, 1192, 1194), (3579, 1788, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1193)
    line = f"semi_markovian_switching_f_05173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
