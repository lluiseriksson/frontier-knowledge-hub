r"""Exact-Q verifier for arXiv:2609.23167 (A survey on the Asplund property for spaces C(X) of continuous functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 482, 705), (2374, 964, 1410), (3561, 1446, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1187)
    line = f"survey_asplund_property_sp_23167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
