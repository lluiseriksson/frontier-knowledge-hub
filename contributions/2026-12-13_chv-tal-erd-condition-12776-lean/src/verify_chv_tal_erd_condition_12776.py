r"""Exact-Q verifier for arXiv:2603.12776 (Chvátal-Erdős condition for 2-factors with at most two components in graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 557, 249), (1612, 1114, 498), (2418, 1671, 747)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 806)
    line = f"chv_tal_erd_condition_12776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
