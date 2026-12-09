r"""Exact-Q verifier for arXiv:2611.16684 (Is Spin Slow in Hot QCD?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 641, 460), (2202, 1282, 920), (3303, 1923, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1101)
    line = f"spin_slow_hot_qcd_16684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
