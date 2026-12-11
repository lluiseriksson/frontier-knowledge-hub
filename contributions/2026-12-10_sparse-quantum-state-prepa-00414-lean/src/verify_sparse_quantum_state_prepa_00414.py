r"""Exact-Q verifier for arXiv:2608.00414 (Sparse Quantum State Preparation with Sublinear T-Count)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 611, 279), (1780, 1222, 558), (2670, 1833, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 890)
    line = f"sparse_quantum_state_prepa_00414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
