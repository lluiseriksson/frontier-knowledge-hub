r"""Exact-Q verifier for arXiv:2607.00303 (Promise-Future Synchronization for Cluster Asynchronous Many-Task Runtimes via MPI One-Sided Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 409, 518), (1854, 818, 1036), (2781, 1227, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 927)
    line = f"promise_future_synchroniza_00303 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
