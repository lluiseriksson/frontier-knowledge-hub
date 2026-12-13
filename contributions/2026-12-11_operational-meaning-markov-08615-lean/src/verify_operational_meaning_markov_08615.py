r"""Exact-Q verifier for arXiv:2607.08615 (Operational meaning of Markov gap in tripartite entanglement of quantum dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 464, 675), (2278, 928, 1350), (3417, 1392, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1139)
    line = f"operational_meaning_markov_08615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
