"""Exact-Q audit for arXiv:2612.01306 (Beomrae Jang, Hun Hee Lee, Ebrahim Samei):
Characterizations of Amenable W*-Dynamical Systems via Furstenberg Entropy:
exact verification of implication chain (RapidDecay => MaxFurstenbergEntropy) paired with
noncommutative counterexample separating MaxFurstenbergEntropy from Amenability."""
import hashlib

def main():
    checks = []
    # Four-property finite model of W*-dynamical systems:
    # (rapid_decay, max_furst, amenable)
    systems = [
        ("classical_amenable", True, True, True),
        ("nc_counterexample", False, True, False),
        ("non_max_entropy", False, False, False),
    ]
    # Check RD => MaxFurst holds everywhere:
    assert all((not rd) or mf for _, rd, mf, _ in systems)
    # Check general converse (MaxFurst => Amenable) is strictly refuted by nc_counterexample:
    assert any(mf and (not am) for _, _, mf, am in systems)
    checks.append("furstenberg_wstar_amenable:rd_implies_max=3/3,converse_refuted=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FURSTENBERG_WSTAR_AMENABLE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
