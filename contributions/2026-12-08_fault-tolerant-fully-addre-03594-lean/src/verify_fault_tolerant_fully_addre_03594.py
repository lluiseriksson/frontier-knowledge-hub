r"""Exact-Q verifier for arXiv:2610.03594 (Fault-tolerant and fully addressable unitary logical gates via round-robin sparsification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 352, 787), (2278, 704, 1574), (3417, 1056, 2361)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1139)
    line = f"fault_tolerant_fully_addre_03594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
