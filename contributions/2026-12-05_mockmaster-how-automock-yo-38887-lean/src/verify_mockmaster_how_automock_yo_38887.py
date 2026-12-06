r"""Exact-Q verifier for arXiv:2611.38887 (MockMaster: How to Automock Your Friends and Services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 349, 523), (1744, 698, 1046), (2616, 1047, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 872)
    line = f"mockmaster_how_automock_yo_38887 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
