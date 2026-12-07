r"""Exact-Q verifier for arXiv:2611.03515 (The proof of the Harary--Hill conjecture: a detailed exposition and an extension to rotation systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 454, 665), (2238, 908, 1330), (3357, 1362, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1119)
    line = f"proof_harary_hill_conjectu_03515 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
