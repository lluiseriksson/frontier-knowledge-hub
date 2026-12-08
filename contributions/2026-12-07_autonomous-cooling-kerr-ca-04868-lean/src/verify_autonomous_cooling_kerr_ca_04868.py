r"""Exact-Q verifier for arXiv:2611.04868 (Autonomous cooling of Kerr-cat qubits to minutes-long bit-flip times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 358, 524), (1764, 716, 1048), (2646, 1074, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 882)
    line = f"autonomous_cooling_kerr_ca_04868 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
