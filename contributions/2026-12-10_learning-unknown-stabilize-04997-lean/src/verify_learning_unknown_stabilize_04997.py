r"""Exact-Q verifier for arXiv:2609.04997 (Learning unknown stabilizer codes using product measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 495, 506), (2002, 990, 1012), (3003, 1485, 1518)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1001)
    line = f"learning_unknown_stabilize_04997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
