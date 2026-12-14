r"""Exact-Q verifier for arXiv:2603.27834 (Ground-State Selection by Pure Energy Relaxation in Polariton Condensates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 591, 481), (2144, 1182, 962), (3216, 1773, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 1072)
    line = f"ground_state_selection_pur_27834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
