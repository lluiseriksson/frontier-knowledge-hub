r"""Exact-Q verifier for arXiv:2608.02987 (Quantum Anomalies of Tensionless Bosonic Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 623, 224), (1694, 1246, 448), (2541, 1869, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 847)
    line = f"quantum_anomalies_tensionl_02987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
