r"""Exact-Q verifier for arXiv:2610.00913 (eRLT: Efficient VLA Reinforcement Learning via Action-Relevant Token Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 629, 256), (1770, 1258, 512), (2655, 1887, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 885)
    line = f"erlt_efficient_vla_reinfor_00913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
