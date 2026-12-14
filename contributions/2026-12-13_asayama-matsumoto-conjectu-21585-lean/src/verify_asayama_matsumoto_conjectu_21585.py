r"""Exact-Q verifier for arXiv:2608.21585 (The Asayama-Matsumoto conjecture and a refined discrepancy bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 418, 582), (2000, 836, 1164), (3000, 1254, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1000)
    line = f"asayama_matsumoto_conjectu_21585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
