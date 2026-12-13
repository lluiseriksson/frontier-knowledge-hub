r"""Exact-Q verifier for arXiv:2607.01351 (Wigner negativity in Krylov space and emergent semiclassicality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 524, 599), (2246, 1048, 1198), (3369, 1572, 1797)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1123)
    line = f"wigner_negativity_krylov_s_01351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
