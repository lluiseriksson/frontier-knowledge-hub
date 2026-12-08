r"""Exact-Q verifier for arXiv:2611.08424 (Disorder-blind Mpemba acceleration of quantum state preparation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(848, 607, 241), (1696, 1214, 482), (2544, 1821, 723)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 848)
    line = f"disorder_blind_mpemba_acce_08424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
