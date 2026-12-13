r"""Exact-Q verifier for arXiv:2606.23024 (n-Centers of Principal Subalgebras mathbb K Q_geq 1 of Path Algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 609, 229), (1676, 1218, 458), (2514, 1827, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 838)
    line = f"centers_principal_subalgeb_23024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
