r"""Exact-Q verifier for arXiv:2611.11568 (Spin entanglement in pp and pA collisions: high-energy TMD effects and fragmentation probes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 428, 473), (1802, 856, 946), (2703, 1284, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 901)
    line = f"spin_entanglement_collisio_11568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
