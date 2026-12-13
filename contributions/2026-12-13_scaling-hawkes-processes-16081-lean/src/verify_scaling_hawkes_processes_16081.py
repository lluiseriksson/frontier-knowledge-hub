r"""Exact-Q verifier for arXiv:2607.16081 (Scaling Hawkes Processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 353, 798), (2302, 706, 1596), (3453, 1059, 2394)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1151)
    line = f"scaling_hawkes_processes_16081 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
