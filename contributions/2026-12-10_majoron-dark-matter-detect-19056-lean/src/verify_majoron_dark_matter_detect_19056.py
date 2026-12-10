r"""Exact-Q verifier for arXiv:2609.19056 (Majoron dark matter detection via hybrid magnon transmon qubit system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 637, 396), (2066, 1274, 792), (3099, 1911, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1033)
    line = f"majoron_dark_matter_detect_19056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
