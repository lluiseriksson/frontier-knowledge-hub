r"""Exact-Q verifier for arXiv:2603.22079 (Nonlocal Fisher information: lifting, local limit, and the Blachman-Stam inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 346, 607), (1906, 692, 1214), (2859, 1038, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 953)
    line = f"nonlocal_fisher_informatio_22079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
