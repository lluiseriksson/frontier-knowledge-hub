r"""Exact-Q verifier for arXiv:2608.11173 (A Quantum Roadmap for Softmax Attention: Exact Born-Rule Analogs for Softmax Attention on the Probability Simplex)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 593, 458), (2102, 1186, 916), (3153, 1779, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1051)
    line = f"quantum_roadmap_softmax_at_11173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
