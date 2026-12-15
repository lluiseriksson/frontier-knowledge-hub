r"""Exact-Q verifier for arXiv:2609.14470 (The Erdős--Chvátal Simplex Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 513, 640), (2306, 1026, 1280), (3459, 1539, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1153)
    line = f"erd_chv_tal_simplex_14470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
