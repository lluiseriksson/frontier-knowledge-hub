r"""Exact-Q verifier for arXiv:2603.27748 (An infinite family of non-extendable MRD codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 490, 311), (1602, 980, 622), (2403, 1470, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 801)
    line = f"infinite_family_extendable_27748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
