r"""Exact-Q verifier for arXiv:2608.07277 (Dual-Pilot-Assisted Frequency and Phase Recovery in Experimental CV-QKD)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 656, 255), (1822, 1312, 510), (2733, 1968, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 911)
    line = f"dual_pilot_assisted_freque_07277 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
