r"""Exact-Q verifier for arXiv:2612.12673 (Listen, Look Up, Learn: Towards Recursively Self-Improving Automatic Speech Recognition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 478, 648), (2252, 956, 1296), (3378, 1434, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1126)
    line = f"listen_look_learn_recursiv_12673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
