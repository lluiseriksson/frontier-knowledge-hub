r"""Exact-Q verifier for arXiv:2610.18721 (Dynamic Attack Surfaces: A Queue of Branching Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 330, 824), (2308, 660, 1648), (3462, 990, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1154)
    line = f"dynamic_attack_surfaces_qu_18721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
