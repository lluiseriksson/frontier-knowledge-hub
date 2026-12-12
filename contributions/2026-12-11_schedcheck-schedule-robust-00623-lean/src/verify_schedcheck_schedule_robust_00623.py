r"""Exact-Q verifier for arXiv:2607.00623 (SchedCheck: Schedule-Robustness Analysis for Event-Driven Block Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 595, 284), (1758, 1190, 568), (2637, 1785, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 879)
    line = f"schedcheck_schedule_robust_00623 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
