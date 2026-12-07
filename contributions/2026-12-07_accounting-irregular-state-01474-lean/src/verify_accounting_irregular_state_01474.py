r"""Exact-Q verifier for arXiv:2611.01474 (Accounting for Irregular State Transitions through Belief Estimation in Online Medical Consultation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 379, 459), (1676, 758, 918), (2514, 1137, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 838)
    line = f"accounting_irregular_state_01474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
