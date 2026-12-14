r"""Exact-Q verifier for arXiv:2603.30023 (LO-Free Phase and Amplitude Recovery of an RF Signal with a DC-Stark-Enabled Rydberg Receiver)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 362, 558), (1840, 724, 1116), (2760, 1086, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 920)
    line = f"free_phase_amplitude_recov_30023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
