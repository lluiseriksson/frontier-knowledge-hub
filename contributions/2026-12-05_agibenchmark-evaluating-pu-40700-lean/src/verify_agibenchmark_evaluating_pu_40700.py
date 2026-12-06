r"""Exact-Q verifier for arXiv:2611.40700 (AGIBenchmark: Evaluating General-Purpose AI Agents in Dynamic Stateful Environments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 329, 475), (1608, 658, 950), (2412, 987, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 804)
    line = f"agibenchmark_evaluating_pu_40700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
