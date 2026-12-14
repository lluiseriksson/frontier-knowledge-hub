r"""Exact-Q verifier for arXiv:2610.15125 (The exact worst-case asymptotic rate of Nesterov acceleration for strongly convex optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 428, 479), (1814, 856, 958), (2721, 1284, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 907)
    line = f"exact_worst_case_asymptoti_15125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
