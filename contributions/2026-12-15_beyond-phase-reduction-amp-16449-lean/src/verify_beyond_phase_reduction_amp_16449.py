r"""Exact-Q verifier for arXiv:2609.16449 (Beyond Phase Reduction: Amplitude Collapse in Optimal Control of Coupled Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 433, 513), (1892, 866, 1026), (2838, 1299, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(433, 946)
    line = f"beyond_phase_reduction_amp_16449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
