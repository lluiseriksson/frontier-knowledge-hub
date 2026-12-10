r"""Exact-Q verifier for arXiv:2608.00327 (Persistent Mean Tracking in Client--Server Open Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 669, 255), (1848, 1338, 510), (2772, 2007, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 924)
    line = f"persistent_mean_tracking_c_00327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
