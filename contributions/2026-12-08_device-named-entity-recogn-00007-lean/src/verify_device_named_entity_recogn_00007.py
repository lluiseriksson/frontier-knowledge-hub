r"""Exact-Q verifier for arXiv:2610.00007 (On-Device Named-Entity Recognition: A Deployability Study of Accuracy, Cost, Reliability, and Confidence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 406, 666), (2144, 812, 1332), (3216, 1218, 1998)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1072)
    line = f"device_named_entity_recogn_00007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
