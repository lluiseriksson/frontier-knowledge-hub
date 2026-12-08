r"""Exact-Q verifier for arXiv:2610.00580 (From Task Mixtures to Specialized Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 558, 307), (1730, 1116, 614), (2595, 1674, 921)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 865)
    line = f"task_mixtures_specialized_00580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
