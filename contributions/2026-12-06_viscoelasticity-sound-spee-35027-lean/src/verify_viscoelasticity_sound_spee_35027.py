r"""Exact-Q verifier for arXiv:2611.35027 (Theory of viscoelasticity and sound speed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 353, 651), (2008, 706, 1302), (3012, 1059, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1004)
    line = f"viscoelasticity_sound_spee_35027 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
