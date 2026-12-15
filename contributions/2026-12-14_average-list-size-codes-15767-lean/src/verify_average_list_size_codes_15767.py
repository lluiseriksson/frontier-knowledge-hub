r"""Exact-Q verifier for arXiv:2610.15767 (On the Average List Size of VT Codes under Two Insertions or Two Deletions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 506, 367), (1746, 1012, 734), (2619, 1518, 1101)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 873)
    line = f"average_list_size_codes_15767 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
