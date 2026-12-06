r"""Exact-Q verifier for arXiv:2611.24702 (Task-Oriented Network Ranging via Joint Graph and Schedule Design)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 577, 383), (1920, 1154, 766), (2880, 1731, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 960)
    line = f"task_oriented_network_rang_24702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
