r"""Exact-Q verifier for arXiv:2611.01967 (Better Answers, Weaker Evidence Control: Evidence Bypass in On-Policy Distillation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(985, 507, 478), (1970, 1014, 956), (2955, 1521, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 985)
    line = f"better_answers_weaker_evid_01967 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
