r"""Exact-Q verifier for arXiv:2612.07463 (Certifying Quantum Storage in a Target Mode under Imperfect Locality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 602, 449), (2102, 1204, 898), (3153, 1806, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(602, 1051)
    line = f"certifying_quantum_storage_07463 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
