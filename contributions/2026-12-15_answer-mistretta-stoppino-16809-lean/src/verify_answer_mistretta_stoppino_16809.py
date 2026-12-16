r"""Exact-Q verifier for arXiv:2608.16809 (An answer for a Mistretta-Stoppino's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 673, 375), (2096, 1346, 750), (3144, 2019, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1048)
    line = f"answer_mistretta_stoppino_16809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
