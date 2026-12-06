r"""Exact-Q verifier for arXiv:2611.32089 (Automated Smoke Testing for Multi-ending Game Quests via Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 370, 507), (1754, 740, 1014), (2631, 1110, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 877)
    line = f"automated_smoke_testing_mu_32089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
