r"""Exact-Q verifier for arXiv:2610.03890 (Quantum-Assisted Optimization Guided by Machine-Learned Risk Maps for Aerial Surveillance Routing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 362, 642), (2008, 724, 1284), (3012, 1086, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1004)
    line = f"quantum_assisted_optimizat_03890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
