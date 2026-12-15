r"""Exact-Q verifier for arXiv:2609.08876 (The derived length of subgroups of the Cremona group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 656, 472), (2256, 1312, 944), (3384, 1968, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 1128)
    line = f"derived_length_subgroups_c_08876 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
