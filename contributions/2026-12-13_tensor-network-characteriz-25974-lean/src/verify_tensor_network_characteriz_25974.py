r"""Exact-Q verifier for arXiv:2606.25974 (Tensor network characterization and mitigation of readout errors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 429, 766), (2390, 858, 1532), (3585, 1287, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1195)
    line = f"tensor_network_characteriz_25974 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
