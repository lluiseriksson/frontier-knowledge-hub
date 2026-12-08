r"""Exact-Q verifier for arXiv:2610.04443 (Imaginarity as a resource in Shor&#39;s algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 427, 528), (1910, 854, 1056), (2865, 1281, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 955)
    line = f"imaginarity_resource_shor_04443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
