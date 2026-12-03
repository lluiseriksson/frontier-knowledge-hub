"""Exact-Q audit for arXiv:2612.02718 (Mathieu Sablik, Juan Pablo Sepulveda):
Cesaro averages along polynomial times: exact modular periodicity P(n + m) == P(n) (mod m)
and quadratic residue distribution n^2 mod 4 in {0, 1}."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Quadratic polynomial P(n) = 3*n^2 + 5*n + 2: verify exact periodicity P(n+m) == P(n) (mod m)
    def P(n): return 3 * n * n + 5 * n + 2
    for m in [3, 4, 5, 7]:
        for n in range(m):
            assert (P(n + m) - P(n)) % m == 0
    checks.append("poly_mod_periodicity_m3_4_5_7=True")

    # Exact Cesaro residue distribution of n^2 mod 4 over period 4: {0, 1, 0, 1} -> 1/2 each on {0,1}, 0 on {2,3}!
    residues = [(n * n) % 4 for n in range(4)]
    assert residues == [0, 1, 0, 1]
    freq = {r: Fraction(residues.count(r), 4) for r in range(4)}
    assert freq == {0: Fraction(1, 2), 1: Fraction(1, 2), 2: Fraction(0), 3: Fraction(0)}
    checks.append("sq_mod4_cesaro_dist={0:1/2,1:1/2,2:0,3:0}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("POLYNOMIAL_CESARO_RESIDUES:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
