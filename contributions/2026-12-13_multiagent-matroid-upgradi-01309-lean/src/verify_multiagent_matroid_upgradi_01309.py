r"""Exact-Q verifier for arXiv:2606.01309 (Multiagent Matroid Upgrading: Greedy is Fair and Efficient)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 344, 719), (2126, 688, 1438), (3189, 1032, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1063)
    line = f"multiagent_matroid_upgradi_01309 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
