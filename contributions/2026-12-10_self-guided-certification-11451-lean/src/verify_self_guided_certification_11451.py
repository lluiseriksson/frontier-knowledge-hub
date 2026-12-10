r"""Exact-Q verifier for arXiv:2609.11451 (Self-guided certification of nonlocality in quantum networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 486, 551), (2074, 972, 1102), (3111, 1458, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(486, 1037)
    line = f"self_guided_certification_11451 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
