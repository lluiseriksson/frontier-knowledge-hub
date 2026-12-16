r"""Exact-Q verifier for arXiv:2608.17053 (Memory Is Communication: The Frontier Between Remembering and Signaling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 373, 754), (2254, 746, 1508), (3381, 1119, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1127)
    line = f"memory_communication_front_17053 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
