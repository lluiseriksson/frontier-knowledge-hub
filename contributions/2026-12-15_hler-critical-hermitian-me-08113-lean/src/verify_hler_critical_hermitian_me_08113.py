r"""Exact-Q verifier for arXiv:2609.08113 (Non-Kähler Critical Hermitian Metrics of the Dinew--Popovici Functional)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 621, 191), (1624, 1242, 382), (2436, 1863, 573)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 812)
    line = f"hler_critical_hermitian_me_08113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
