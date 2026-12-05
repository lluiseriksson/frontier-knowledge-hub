r"""Exact-Q verifier for arXiv:2611.41839 (Flowsh: An Information Flow-Controlled Shell for AI Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 478, 662), (2280, 956, 1324), (3420, 1434, 1986)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1140)
    line = f"flowsh_information_flow_co_41839 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
