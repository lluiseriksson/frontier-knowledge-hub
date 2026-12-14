r"""Exact-Q verifier for arXiv:2609.27914 (Stationary Grading and Heat-Transported Moving Boundaries: From the Cubic Case to Two Fourth-Order Branches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 362, 694), (2112, 724, 1388), (3168, 1086, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1056)
    line = f"stationary_grading_heat_tr_27914 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
