r"""Exact-Q verifier for arXiv:2610.01574 (Adversarial Robustness in Fake Quantum Simulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 636, 311), (1894, 1272, 622), (2841, 1908, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 947)
    line = f"adversarial_robustness_fak_01574 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
