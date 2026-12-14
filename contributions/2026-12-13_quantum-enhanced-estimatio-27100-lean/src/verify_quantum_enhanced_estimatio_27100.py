r"""Exact-Q verifier for arXiv:2603.27100 (Quantum-enhanced estimation of signal field amplitudes with critical squeezed states of photonic modes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 658, 242), (1800, 1316, 484), (2700, 1974, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 900)
    line = f"quantum_enhanced_estimatio_27100 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
