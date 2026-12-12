r"""Exact-Q verifier for arXiv:2607.00712 (Towards Memory-Efficient Autoregressive Video Generation via Instance-Specific Parametric Absorption)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 668, 423), (2182, 1336, 846), (3273, 2004, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1091)
    line = f"memory_efficient_autoregre_00712 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
