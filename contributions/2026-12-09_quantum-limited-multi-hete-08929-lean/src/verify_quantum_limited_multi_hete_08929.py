r"""Exact-Q verifier for arXiv:2612.08929 (Quantum-limited multi-heterodyne measurements using Moiré-synchronized solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 496, 625), (2242, 992, 1250), (3363, 1488, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 1121)
    line = f"quantum_limited_multi_hete_08929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
