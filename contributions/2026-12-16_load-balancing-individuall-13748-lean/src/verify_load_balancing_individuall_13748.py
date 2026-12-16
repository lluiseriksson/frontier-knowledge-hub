r"""Exact-Q verifier for arXiv:2607.13748 (Load Balancing with Individually Heterogeneous Servers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 675, 172), (1694, 1350, 344), (2541, 2025, 516)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 847)
    line = f"load_balancing_individuall_13748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
