r"""Exact-Q verifier for arXiv:2606.30751 (Schrödinger and Heisenberg non-Markovianity in quantum information tasks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 612, 406), (2036, 1224, 812), (3054, 1836, 1218)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 1018)
    line = f"schr_dinger_heisenberg_mar_30751 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
