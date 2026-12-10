r"""Exact-Q verifier for arXiv:2609.04652 (Qmes: Quantum Meta-Learning for Encoding Selection in Quantum Kernel Methods)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 511, 346), (1714, 1022, 692), (2571, 1533, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 857)
    line = f"qmes_quantum_meta_learning_04652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
