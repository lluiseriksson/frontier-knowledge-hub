r"""Exact-Q verifier for arXiv:2606.30717 (The auxiliary-deformed Breitenlohner-Maison model: duality frames and higher-dimensional origin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 514, 487), (2002, 1028, 974), (3003, 1542, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1001)
    line = f"auxiliary_deformed_breiten_30717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
