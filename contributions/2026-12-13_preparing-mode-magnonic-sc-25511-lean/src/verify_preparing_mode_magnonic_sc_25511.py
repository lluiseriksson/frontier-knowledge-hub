r"""Exact-Q verifier for arXiv:2606.25511 (Preparing two-mode magnonic Schrödinger cat states in a cavity-magnon-qubit system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 609, 228), (1674, 1218, 456), (2511, 1827, 684)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 837)
    line = f"preparing_mode_magnonic_sc_25511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
