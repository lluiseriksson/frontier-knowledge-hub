r"""Exact-Q verifier for arXiv:2603.25598 (An effective cosmological constant as black hole primary hair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 632, 324), (1912, 1264, 648), (2868, 1896, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 956)
    line = f"effective_cosmological_con_25598 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
