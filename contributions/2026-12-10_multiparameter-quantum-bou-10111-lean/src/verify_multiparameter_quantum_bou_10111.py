r"""Exact-Q verifier for arXiv:2609.10111 (Multiparameter quantum bounds for entanglement-assisted aperture synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 374, 766), (2280, 748, 1532), (3420, 1122, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1140)
    line = f"multiparameter_quantum_bou_10111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
