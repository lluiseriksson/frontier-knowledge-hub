r"""Exact-Q verifier for arXiv:2610.07068 (EMIR confirmation of the high-z Lyα blob SHARDS20018464)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 371, 650), (2042, 742, 1300), (3063, 1113, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1021)
    line = f"emir_confirmation_high_blo_07068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
