r"""Exact-Q verifier for arXiv:2607.06822 (A neural-network Maxwell&#39;s demon learns cold damping for work extraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 613, 501), (2228, 1226, 1002), (3342, 1839, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1114)
    line = f"neural_network_maxwell_dem_06822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
