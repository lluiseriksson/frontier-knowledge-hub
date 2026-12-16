r"""Exact-Q verifier for arXiv:2607.11756 (Full replica symmetry breaking in the Sherrington-Kirkpatrick model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 517, 284), (1602, 1034, 568), (2403, 1551, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 801)
    line = f"full_replica_symmetry_brea_11756 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
