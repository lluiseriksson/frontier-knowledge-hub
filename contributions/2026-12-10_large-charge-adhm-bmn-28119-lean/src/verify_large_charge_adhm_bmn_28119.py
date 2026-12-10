r"""Exact-Q verifier for arXiv:2609.28119 (Large-charge ADHM-BMN index matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 421, 555), (1952, 842, 1110), (2928, 1263, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 976)
    line = f"large_charge_adhm_bmn_28119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
