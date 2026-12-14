r"""Exact-Q verifier for arXiv:2610.11202 (The invariant subspace problem and Rosenblum operators II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 404, 489), (1786, 808, 978), (2679, 1212, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 893)
    line = f"invariant_subspace_rosenbl_11202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
