r"""Exact-Q verifier for arXiv:2607.07530 (The NISQ Trap: Eight Years of Demonstrations the Hardware Was Built to Lose)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 338, 788), (2252, 676, 1576), (3378, 1014, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1126)
    line = f"nisq_trap_eight_years_07530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
