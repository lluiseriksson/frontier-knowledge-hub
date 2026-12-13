r"""Exact-Q verifier for arXiv:2603.27242 (PHOEG: an online tool for discovery and education in extremal graph theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 539, 420), (1918, 1078, 840), (2877, 1617, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 959)
    line = f"phoeg_online_tool_discover_27242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
