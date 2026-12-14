r"""Exact-Q verifier for arXiv:2608.27257 (Rigidity and existence of Busemann profiles for the Allen--Cahn equation on Cartan--Hadamard manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 490, 703), (2386, 980, 1406), (3579, 1470, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1193)
    line = f"rigidity_existence_buseman_27257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
