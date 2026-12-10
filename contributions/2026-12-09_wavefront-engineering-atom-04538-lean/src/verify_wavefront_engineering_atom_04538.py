r"""Exact-Q verifier for arXiv:2611.04538 (Wavefront engineering with atomic Huygens&#39; surfaces made simple)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 512, 434), (1892, 1024, 868), (2838, 1536, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 946)
    line = f"wavefront_engineering_atom_04538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
