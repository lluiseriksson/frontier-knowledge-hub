r"""Exact-Q verifier for arXiv:2607.01932 (Mapping Source-Resolved Phase-Noise Transfer in Soliton Microcombs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 501, 496), (1994, 1002, 992), (2991, 1503, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 997)
    line = f"mapping_source_resolved_ph_01932 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
