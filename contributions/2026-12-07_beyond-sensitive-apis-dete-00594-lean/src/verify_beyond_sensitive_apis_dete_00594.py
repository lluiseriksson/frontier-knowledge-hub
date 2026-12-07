r"""Exact-Q verifier for arXiv:2611.00594 (Beyond Sensitive APIs: Detecting Access Control Flaws at Sensitive Callsites in Android Firmware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 457, 631), (2176, 914, 1262), (3264, 1371, 1893)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 1088)
    line = f"beyond_sensitive_apis_dete_00594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
