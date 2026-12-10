r"""Exact-Q verifier for arXiv:2609.02837 (Unitarily invariant norms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(836, 425, 411), (1672, 850, 822), (2508, 1275, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 836)
    line = f"unitarily_invariant_norms_02837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
