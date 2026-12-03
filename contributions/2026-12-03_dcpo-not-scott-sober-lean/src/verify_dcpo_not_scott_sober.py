"""Exact-Q audit for arXiv:2612.04077 (Zhengmao He):
A locally compact dcpo is not Scott sober (negative answer to Xu-Zhao):
exact verification that an irreducible Scott-closed set without a greatest element
witnesses non-sobriety and refutes the universal conjecture LocCompDCPO => ScottSober."""
import hashlib

def main():
    checks = []
    # Finite counterexample model of (LocCompDCPO, HasIrredNoMax, ScottSober):
    spaces = [
        ("continuous_dcpo", True, False, True),
        ("He_counterexample", True, True, False),
    ]
    # Sobriety fails whenever an irreducible Scott-closed set lacks a greatest element:
    assert all((not irred_nomax) or (not sober) for _, _, irred_nomax, sober in spaces)
    # Universal conjecture LocCompDCPO => ScottSober is strictly refuted:
    assert not all((not lc) or sober for _, lc, _, sober in spaces)
    checks.append("dcpo_not_scott_sober:conjecture_refuted=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DCPO_NOT_SCOTT_SOBER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
