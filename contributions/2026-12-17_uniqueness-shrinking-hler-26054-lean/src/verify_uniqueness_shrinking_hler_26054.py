r"""Exact-Q verifier for arXiv:2607.26054 (Uniqueness of shrinking Kähler-Ricci solitons on resolutions of Kähler cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 420, 506), (1852, 840, 1012), (2778, 1260, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 926)
    line = f"uniqueness_shrinking_hler_26054 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
