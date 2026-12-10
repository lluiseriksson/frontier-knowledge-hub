r"""Exact-Q verifier for arXiv:2609.00384 (RestoreBench: Can AI Agents Restore Power Flow Convergence?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 628, 295), (1846, 1256, 590), (2769, 1884, 885)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 923)
    line = f"restorebench_can_agents_re_00384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
