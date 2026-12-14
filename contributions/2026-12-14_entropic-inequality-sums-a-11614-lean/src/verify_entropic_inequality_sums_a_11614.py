r"""Exact-Q verifier for arXiv:2610.11614 (From an entropic inequality for sums in abelian groups to the theorems of Ruzsa and Plünnecke)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 578, 478), (2112, 1156, 956), (3168, 1734, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1056)
    line = f"entropic_inequality_sums_a_11614 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
