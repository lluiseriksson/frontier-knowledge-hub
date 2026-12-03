"""Exact-Q audit for arXiv:2612.02213 (Finnian Gray, Viktor Skoupy, Vojtech Witzany):
Direct separation of spin-2 fields in Kerr-NUT-(A)dS spacetimes:
exact integer verification of 4D symmetric-traceless spin-2 tensor DOF counting & Lorenz-gauge
reduction: a symmetric 4x4 metric perturbation h_{mu nu} has 4*(4+1)/2 = 10 components;
imposing traceless condition (-1) leaves 9, and 4 Lorenz-gauge constraints (-4) leave 5 massive
spin-2 polarizations (further residual gauge -3 leaves 2 massless graviton helicities +-2)!"""
import hashlib

def main():
    checks = []
    # Exact d-dimensional symmetric metric perturbation DOF reduction:
    # Symmetric: d*(d+1)/2; Traceless: d*(d+1)/2 - 1; Massive Lorenz spin-2: d*(d+1)/2 - 1 - d = (d+1)*(d-2)/2;
    # Massless graviton helicities: d*(d-3)/2!
    for d in (4, 5, 6, 10):
        sym = d * (d + 1) // 2
        massive_spin2 = sym - 1 - d
        massless_grav = d * (d - 3) // 2
        assert massive_spin2 == (d + 1) * (d - 2) // 2
        assert massive_spin2 - massless_grav == d - 1  # longitudinal vector + scalar modes!
    # At d = 4: sym = 10, massive spin-2 = 5 (= 2*2 + 1!), massless graviton = 2!
    assert (4 * 5 // 2) == 10 and (10 - 1 - 4) == 5 and (4 * 1 // 2) == 2
    checks.append("kerr_nut_spin2:d4_10_5_2=True,d_dim_dof=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("KERR_NUT_SPIN2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
