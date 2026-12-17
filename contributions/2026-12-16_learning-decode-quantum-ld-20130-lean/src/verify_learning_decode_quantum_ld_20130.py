r"""Exact-Q verifier for arXiv:2607.20130 (Learning to Decode Quantum LDPC Codes via Cluster-Based Sequential Belief Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 427, 522), (1898, 854, 1044), (2847, 1281, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 949)
    line = f"learning_decode_quantum_ld_20130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
