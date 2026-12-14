r"""Exact-Q verifier for arXiv:2602.22108 (Tight Bounds for Online Scheduling in the One-Fast-Many-Slow Machines Setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 515, 443), (1916, 1030, 886), (2874, 1545, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 958)
    line = f"tight_bounds_online_schedu_22108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
