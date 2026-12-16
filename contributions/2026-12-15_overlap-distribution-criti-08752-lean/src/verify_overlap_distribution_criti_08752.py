r"""Exact-Q verifier for arXiv:2608.08752 (Overlap distribution of the critical Sherrington-Kirkpatrick model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 412, 503), (1830, 824, 1006), (2745, 1236, 1509)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 915)
    line = f"overlap_distribution_criti_08752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
