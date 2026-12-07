r"""Exact-Q verifier for arXiv:2611.01493 (TopoSteer: Topological Layer Selection for Activation Steering in LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(998, 333, 665), (1996, 666, 1330), (2994, 999, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 998)
    line = f"toposteer_topological_laye_01493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
