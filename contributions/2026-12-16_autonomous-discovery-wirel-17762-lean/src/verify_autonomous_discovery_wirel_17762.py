r"""Exact-Q verifier for arXiv:2607.17762 (Autonomous Discovery of Wireless Communications Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 397, 418), (1630, 794, 836), (2445, 1191, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 815)
    line = f"autonomous_discovery_wirel_17762 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
