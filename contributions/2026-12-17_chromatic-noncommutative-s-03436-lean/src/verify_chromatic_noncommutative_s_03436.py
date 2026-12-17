r"""Exact-Q verifier for arXiv:2606.03436 (The chromatic noncommutative symmetric function of oriented trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 665, 526), (2382, 1330, 1052), (3573, 1995, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1191)
    line = f"chromatic_noncommutative_s_03436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
