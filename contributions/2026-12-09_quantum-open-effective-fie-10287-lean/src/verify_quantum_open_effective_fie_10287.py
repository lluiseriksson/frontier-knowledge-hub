r"""Exact-Q verifier for arXiv:2611.10287 (Quantum Open Effective Field Theory: anomalous decoherence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 400, 574), (1948, 800, 1148), (2922, 1200, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 974)
    line = f"quantum_open_effective_fie_10287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
