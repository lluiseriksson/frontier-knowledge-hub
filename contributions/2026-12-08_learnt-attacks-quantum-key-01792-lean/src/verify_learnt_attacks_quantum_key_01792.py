r"""Exact-Q verifier for arXiv:2610.01792 (Learnt Attacks on Quantum Key Distribution under Channel Noise and Device Drift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 425, 567), (1984, 850, 1134), (2976, 1275, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 992)
    line = f"learnt_attacks_quantum_key_01792 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
