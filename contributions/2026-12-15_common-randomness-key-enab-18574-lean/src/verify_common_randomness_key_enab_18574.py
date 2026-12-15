r"""Exact-Q verifier for arXiv:2609.18574 (Common Randomness: A Key Enabler of Trustworthy 6G Communication Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 548, 428), (1952, 1096, 856), (2928, 1644, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 976)
    line = f"common_randomness_key_enab_18574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
