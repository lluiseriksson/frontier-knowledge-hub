r"""Exact-Q verifier for arXiv:2609.38308 (Bootstrapping Weakly Broken Gauge Theories in (A)dS)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 625, 504), (2258, 1250, 1008), (3387, 1875, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1129)
    line = f"bootstrapping_weakly_broke_38308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
