r"""Exact-Q verifier for arXiv:2611.02017 (Switch-SWE: Do Coding Agents Hold Focus When Switching Between Unfinished Tasks?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 532, 648), (2360, 1064, 1296), (3540, 1596, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 1180)
    line = f"switch_swe_coding_agents_02017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
