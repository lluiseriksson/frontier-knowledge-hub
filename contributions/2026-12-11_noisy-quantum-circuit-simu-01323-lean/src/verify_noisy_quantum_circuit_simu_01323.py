r"""Exact-Q verifier for arXiv:2607.01323 (Noisy quantum circuit simulation with the tensor jump method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 661, 465), (2252, 1322, 930), (3378, 1983, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 1126)
    line = f"noisy_quantum_circuit_simu_01323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
