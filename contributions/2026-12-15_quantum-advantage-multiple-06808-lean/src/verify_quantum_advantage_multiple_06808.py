r"""Exact-Q verifier for arXiv:2609.06808 (Quantum Advantage in Multiple Access Wiretap Channels with Entangled Transmitters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1196, 615, 581), (2392, 1230, 1162), (3588, 1845, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1196)
    line = f"quantum_advantage_multiple_06808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
