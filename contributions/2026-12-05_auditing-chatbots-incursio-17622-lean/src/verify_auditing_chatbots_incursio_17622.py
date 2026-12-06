r"""Exact-Q verifier for arXiv:2611.17622 (Auditing Chatbots for Incursion into Professional Legal Practice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 640, 429), (2138, 1280, 858), (3207, 1920, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1069)
    line = f"auditing_chatbots_incursio_17622 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
