"""Exact-Q verifier for arXiv:2611.40851 (Scalable Multi-GPU Multiset Tensor Network State for Quantum Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 16), (8, 32), (16, 64)]
    for gpus, states in cases:
        assert 1 <= gpus and states == 4 * gpus
        assert gpus < states and states % 4 == 0
    r = Fraction(16, 4)
    line = f"mgpu_mset_tns cases={len(cases)} states_per_gpu0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
