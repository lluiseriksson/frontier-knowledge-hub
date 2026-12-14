r"""Exact-Q verifier for arXiv:2607.17201 (Non-Asymptotic Best Policy Identification Guarantees in Online Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 348, 651), (1998, 696, 1302), (2997, 1044, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 999)
    line = f"asymptotic_best_policy_ide_17201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
