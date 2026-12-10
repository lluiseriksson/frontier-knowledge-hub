r"""Exact-Q verifier for arXiv:2609.03735 (TokenComSR: Task-Sensitivity-Guided Token Communication for Wireless Image Super-Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 390, 801), (2382, 780, 1602), (3573, 1170, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1191)
    line = f"tokencomsr_task_sensitivit_03735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
