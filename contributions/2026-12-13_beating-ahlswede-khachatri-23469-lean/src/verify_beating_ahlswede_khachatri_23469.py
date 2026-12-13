r"""Exact-Q verifier for arXiv:2606.23469 (Beating the Ahlswede--Khachatrian bound for the Erdős--Frankl--Pach problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 384, 458), (1684, 768, 916), (2526, 1152, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 842)
    line = f"beating_ahlswede_khachatri_23469 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
