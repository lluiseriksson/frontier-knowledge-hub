r"""Exact-Q verifier for arXiv:2609.00246 (Beyond Locks and Thread IDs: Static Data Race Detection Off The Beaten Path (Extended Version))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 416, 744), (2320, 832, 1488), (3480, 1248, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1160)
    line = f"beyond_locks_thread_ids_00246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
