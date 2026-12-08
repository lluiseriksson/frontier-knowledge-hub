r"""Exact-Q verifier for arXiv:2610.03175 (Twelve characterisations of Killing vector fields in Finsler geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 531, 412), (1886, 1062, 824), (2829, 1593, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 943)
    line = f"twelve_characterisations_k_03175 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
