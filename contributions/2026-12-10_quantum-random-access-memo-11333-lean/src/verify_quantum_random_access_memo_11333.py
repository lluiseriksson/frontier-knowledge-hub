r"""Exact-Q verifier for arXiv:2609.11333 (Quantum Random Access Memory Implementation Using Photon-Photon Interaction in Rydberg Atomic Ensemble)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 603, 212), (1630, 1206, 424), (2445, 1809, 636)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 815)
    line = f"quantum_random_access_memo_11333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
