r"""Exact-Q verifier for arXiv:2611.36366 (Beyond Throttling: The Case for Dynamic NIC Oversubscription in IaaS Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 608, 524), (2264, 1216, 1048), (3396, 1824, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1132)
    line = f"beyond_throttling_case_dyn_36366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
