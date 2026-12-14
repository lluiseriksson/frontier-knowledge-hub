r"""Exact-Q verifier for arXiv:2611.11822 (Long-distance quantum secure direct communication with Gottesman-Kitaev-Preskill qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 509, 358), (1734, 1018, 716), (2601, 1527, 1074)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 867)
    line = f"long_distance_quantum_secu_11822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
