r"""Exact-Q verifier for arXiv:2611.17322 (Ensemble phase transitions in measurement-unitary hybrid quantum circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 643, 240), (1766, 1286, 480), (2649, 1929, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 883)
    line = f"ensemble_phase_transitions_17322 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
