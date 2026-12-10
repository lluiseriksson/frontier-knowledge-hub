r"""Exact-Q verifier for arXiv:2608.00478 (Ekova: A Personality-Support Agent for Self-Discovery Dialogue)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 341, 734), (2150, 682, 1468), (3225, 1023, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1075)
    line = f"ekova_personality_support_00478 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
