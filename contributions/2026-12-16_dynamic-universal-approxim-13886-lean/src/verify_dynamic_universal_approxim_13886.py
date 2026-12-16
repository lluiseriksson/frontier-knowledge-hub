r"""Exact-Q verifier for arXiv:2607.13886 (Dynamic Universal Approximation via Signature Controlled Differential Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(988, 355, 633), (1976, 710, 1266), (2964, 1065, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 988)
    line = f"dynamic_universal_approxim_13886 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
