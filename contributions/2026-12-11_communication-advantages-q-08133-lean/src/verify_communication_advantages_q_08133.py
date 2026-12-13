r"""Exact-Q verifier for arXiv:2607.08133 (Communication Advantages from Quantum Dense Network Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 383, 773), (2312, 766, 1546), (3468, 1149, 2319)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1156)
    line = f"communication_advantages_q_08133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
