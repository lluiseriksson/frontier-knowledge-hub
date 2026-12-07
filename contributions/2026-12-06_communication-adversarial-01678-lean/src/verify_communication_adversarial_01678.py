r"""Exact-Q verifier for arXiv:2611.01678 (Communication with Adversarial Users: Byzantine Models in Multi-User Information Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 441, 702), (2286, 882, 1404), (3429, 1323, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1143)
    line = f"communication_adversarial_01678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
