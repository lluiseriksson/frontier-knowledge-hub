"""Exact-Q audit for arXiv:2612.04339 (Rafael Almada, Nuno Araujo, Pedro Patricio):
Cell-size heterogeneity in epithelial tissues: mean-preserving threshold
broadening lowers the susceptible-cell activation threshold T - delta < T,
creating sub-threshold mechanochemical recruitment pathways."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Homogeneous activation threshold T = 5 vs heterogeneous pair (T - d, T + d) with d = 3/2
    T = Fraction(5)
    d = Fraction(3, 2)
    t_lo, t_hi = T - d, T + d
    assert (t_lo + t_hi) / 2 == T
    assert ((t_lo - T)**2 + (t_hi - T)**2) / 2 == d**2 == Fraction(9, 4) > 0
    # Driving stress sigma = 4 lies in [7/2, 5): dormant in homogeneous tissue, active in heterogeneous!
    sigma = Fraction(4)
    assert t_lo <= sigma < T < t_hi
    checks.append(f"susceptible_window=[{t_lo},{T}),sigma={sigma},var={d**2}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EPITHELIAL_MECHANOCHEMICAL_REACH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
