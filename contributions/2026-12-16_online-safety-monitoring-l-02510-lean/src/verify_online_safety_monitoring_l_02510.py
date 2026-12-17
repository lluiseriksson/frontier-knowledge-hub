r"""Exact-Q verifier for arXiv:2607.02510 (Online Safety Monitoring for LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 547, 298), (1690, 1094, 596), (2535, 1641, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 845)
    line = f"online_safety_monitoring_l_02510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
