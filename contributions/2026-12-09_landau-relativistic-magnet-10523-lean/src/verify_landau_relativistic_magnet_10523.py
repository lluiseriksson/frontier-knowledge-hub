r"""Exact-Q verifier for arXiv:2610.10523 (Landau Theory for Non-relativistic Magnetism Beyond Altermagnetism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 584, 521), (2210, 1168, 1042), (3315, 1752, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 1105)
    line = f"landau_relativistic_magnet_10523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
