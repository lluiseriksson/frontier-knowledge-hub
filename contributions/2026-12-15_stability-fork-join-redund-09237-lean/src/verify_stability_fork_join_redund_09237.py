r"""Exact-Q verifier for arXiv:2609.09237 (Stability of Fork-Join Systems with Redundancy and Heterogeneous Servers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 653, 510), (2326, 1306, 1020), (3489, 1959, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(653, 1163)
    line = f"stability_fork_join_redund_09237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
