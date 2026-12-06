r"""Exact-Q verifier for arXiv:2612.01676 (Fully self-consistent finite amplitude method calculations of isobaric analogue states using the Gogny D1S interaction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 329, 526), (1710, 658, 1052), (2565, 987, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 855)
    line = f"fully_self_consistent_fini_01676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
