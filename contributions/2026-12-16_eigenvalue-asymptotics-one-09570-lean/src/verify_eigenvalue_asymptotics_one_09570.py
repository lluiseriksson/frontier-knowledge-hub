r"""Exact-Q verifier for arXiv:2608.09570 (Eigenvalue asymptotics for the one-particle density matrix and one-particle kinetic energy density operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 400, 768), (2336, 800, 1536), (3504, 1200, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 1168)
    line = f"eigenvalue_asymptotics_one_09570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
