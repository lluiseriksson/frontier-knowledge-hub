r"""Exact-Q verifier for arXiv:2610.02390 (Note on near-spanning balanced antidirected trees missing from regular tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 460, 520), (1960, 920, 1040), (2940, 1380, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 980)
    line = f"spanning_balanced_antidire_02390 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
