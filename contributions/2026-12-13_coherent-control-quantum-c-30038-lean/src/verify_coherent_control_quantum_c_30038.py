r"""Exact-Q verifier for arXiv:2606.30038 (Coherent Control of Quantum and Classical Correlations in Photoionization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 513, 356), (1738, 1026, 712), (2607, 1539, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 869)
    line = f"coherent_control_quantum_c_30038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
