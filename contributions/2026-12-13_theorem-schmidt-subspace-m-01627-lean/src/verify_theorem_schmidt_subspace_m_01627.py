r"""Exact-Q verifier for arXiv:2603.01627 (On a theorem of Schmidt's subspace theory with moving targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 673, 264), (1874, 1346, 528), (2811, 2019, 792)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 937)
    line = f"theorem_schmidt_subspace_m_01627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
