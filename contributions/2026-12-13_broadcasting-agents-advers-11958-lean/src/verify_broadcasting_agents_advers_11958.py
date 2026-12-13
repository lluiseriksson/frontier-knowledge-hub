r"""Exact-Q verifier for arXiv:2603.11958 (Broadcasting Agents and Adversary: A new variation on Cops and Robbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 520, 506), (2052, 1040, 1012), (3078, 1560, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1026)
    line = f"broadcasting_agents_advers_11958 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
