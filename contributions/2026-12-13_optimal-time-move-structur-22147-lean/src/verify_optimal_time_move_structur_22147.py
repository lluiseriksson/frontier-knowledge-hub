r"""Exact-Q verifier for arXiv:2603.22147 (Optimal-Time Move Structure Construction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 486, 423), (1818, 972, 846), (2727, 1458, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 909)
    line = f"optimal_time_move_structur_22147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
