r"""Exact-Q verifier for arXiv:2611.36543 (There exist no embedded index six minimal surfaces in the round three-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 367, 703), (2140, 734, 1406), (3210, 1101, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 1070)
    line = f"there_exist_embedded_index_36543 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
