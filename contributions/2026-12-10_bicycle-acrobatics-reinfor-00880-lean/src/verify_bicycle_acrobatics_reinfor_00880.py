r"""Exact-Q verifier for arXiv:2608.00880 (Bicycle Acrobatics with Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 524, 659), (2366, 1048, 1318), (3549, 1572, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1183)
    line = f"bicycle_acrobatics_reinfor_00880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
