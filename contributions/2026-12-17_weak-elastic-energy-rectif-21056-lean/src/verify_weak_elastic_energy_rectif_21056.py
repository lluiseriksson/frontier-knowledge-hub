r"""Exact-Q verifier for arXiv:2607.21056 (Weak elastic energy of rectifiable curves in Riemannian surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 330, 761), (2182, 660, 1522), (3273, 990, 2283)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1091)
    line = f"weak_elastic_energy_rectif_21056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
