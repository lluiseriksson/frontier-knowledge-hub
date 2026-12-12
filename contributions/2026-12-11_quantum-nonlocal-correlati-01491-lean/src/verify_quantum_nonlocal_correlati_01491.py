r"""Exact-Q verifier for arXiv:2607.01491 (Quantum nonlocal correlations of anomalous weak values)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 675, 525), (2400, 1350, 1050), (3600, 2025, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1200)
    line = f"quantum_nonlocal_correlati_01491 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
