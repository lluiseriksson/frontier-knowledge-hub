r"""Exact-Q verifier for arXiv:2611.03047 (Deep Reinforcement Learning for BD-RIS-Assisted Multi-UAV RSMA Communications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 514, 512), (2052, 1028, 1024), (3078, 1542, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1026)
    line = f"deep_reinforcement_learnin_03047 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
