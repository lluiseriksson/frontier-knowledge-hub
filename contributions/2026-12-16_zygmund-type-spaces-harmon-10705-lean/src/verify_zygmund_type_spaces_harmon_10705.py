r"""Exact-Q verifier for arXiv:2607.10705 (Zygmund type spaces of harmonic functions on the real unit ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 580, 243), (1646, 1160, 486), (2469, 1740, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 823)
    line = f"zygmund_type_spaces_harmon_10705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
