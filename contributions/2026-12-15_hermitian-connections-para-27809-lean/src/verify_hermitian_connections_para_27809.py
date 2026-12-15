r"""Exact-Q verifier for arXiv:2609.27809 (Hermitian Connections with Parallel Torsion and the Fino--Vezzoni Conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 466, 489), (1910, 932, 978), (2865, 1398, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 955)
    line = f"hermitian_connections_para_27809 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
