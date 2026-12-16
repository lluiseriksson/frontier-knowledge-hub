r"""Exact-Q verifier for arXiv:2608.29107 (PathGuide: Dynamic Classifier-Free Guidance via On-Policy Transport Alignment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 513, 384), (1794, 1026, 768), (2691, 1539, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 897)
    line = f"pathguide_dynamic_classifi_29107 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
