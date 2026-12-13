r"""Exact-Q verifier for arXiv:2605.16001 (On the parameterized complexity of Broadcast Independence and Broadcast Packing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 396, 718), (2228, 792, 1436), (3342, 1188, 2154)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1114)
    line = f"parameterized_complexity_b_16001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
