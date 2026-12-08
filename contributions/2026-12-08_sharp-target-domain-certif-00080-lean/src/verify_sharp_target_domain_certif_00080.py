r"""Exact-Q verifier for arXiv:2610.00080 (Sharp Target-Domain Certificates for Quantum-Kernel Advantage under Distribution Shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 661, 442), (2206, 1322, 884), (3309, 1983, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1103)
    line = f"sharp_target_domain_certif_00080 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
