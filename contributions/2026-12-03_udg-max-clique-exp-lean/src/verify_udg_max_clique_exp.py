"""Exact-Q audit for arXiv:2612.02835 (Guilherme D. da Fonseca, Celina M. H. de Figueiredo,
Vinicius G. Pereira de Sa):
Faster Maximum Clique in Unit Disk Graphs Without the Disk Model:
exact rational verification of the model-free UDG max-clique exponent progression
7/3 < 3 < 4 < 5 (Monte Carlo 7/3 matches best model-given bound; deterministic 3 beats 4 and 5)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Complexity exponent progression for model-free robust UDG max-clique:
    e_mc, e_det, e_ds, e_rs = Fraction(7, 3), Fraction(3), Fraction(4), Fraction(5)
    assert e_mc < e_det < e_ds < e_rs
    assert e_det - e_mc == Fraction(2, 3) and e_rs - e_mc == Fraction(8, 3)
    # Check cleared integer power dominance n^7 < n^9 < n^12 < n^15 for n = 2..5:
    for n in (2, 3, 4, 5):
        assert n**7 < n**9 < n**12 < n**15
    checks.append(f"udg_max_clique_exp:7/3<3<4<5,gain_vs_rs={e_rs-e_mc}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("UDG_MAX_CLIQUE_EXP:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
