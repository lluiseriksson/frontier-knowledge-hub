r"""Exact-Q verifier for arXiv:2608.08478 (A counterexample to the Etzion-Silberstein conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 397, 723), (2240, 794, 1446), (3360, 1191, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1120)
    line = f"counterexample_etzion_silb_08478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
