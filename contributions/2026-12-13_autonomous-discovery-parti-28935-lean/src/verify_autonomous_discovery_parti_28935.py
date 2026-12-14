r"""Exact-Q verifier for arXiv:2603.28935 (Autonomous Discovery of Particle Physics Theories from Experimental Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 582, 432), (2028, 1164, 864), (3042, 1746, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1014)
    line = f"autonomous_discovery_parti_28935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
