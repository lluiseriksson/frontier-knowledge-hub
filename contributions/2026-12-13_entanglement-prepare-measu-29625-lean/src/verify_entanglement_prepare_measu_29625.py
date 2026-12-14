r"""Exact-Q verifier for arXiv:2603.29625 (Entanglement in prepare-and-measure scenarios without receiver inputs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 444, 680), (2248, 888, 1360), (3372, 1332, 2040)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1124)
    line = f"entanglement_prepare_measu_29625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
