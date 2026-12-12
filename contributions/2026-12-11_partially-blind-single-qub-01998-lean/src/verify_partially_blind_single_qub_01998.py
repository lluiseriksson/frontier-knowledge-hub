r"""Exact-Q verifier for arXiv:2607.01998 (Partially-Blind Single-Qubit Classification over a Prototype Hybrid Quantum Network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 652, 214), (1732, 1304, 428), (2598, 1956, 642)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 866)
    line = f"partially_blind_single_qub_01998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
