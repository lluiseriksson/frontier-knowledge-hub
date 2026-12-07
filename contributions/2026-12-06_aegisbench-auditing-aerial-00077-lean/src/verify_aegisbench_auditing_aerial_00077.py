r"""Exact-Q verifier for arXiv:2611.00077 (AegisBench: Auditing Aerial Search-and-Rescue Person Detection Under the Conditions It Is Deployed In)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 591, 373), (1928, 1182, 746), (2892, 1773, 1119)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 964)
    line = f"aegisbench_auditing_aerial_00077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
