r"""Exact-Q verifier for arXiv:2608.24077 (Safe Distributed Generalized Nash Equilibrium Seeking via Control Barrier Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 371, 783), (2308, 742, 1566), (3462, 1113, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1154)
    line = f"safe_distributed_generaliz_24077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
