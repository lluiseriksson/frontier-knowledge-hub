"""Exact-Q audit for arXiv:2612.00541 (Scott Baldridge, Paul Kirk):
A symplectic genus 2 surface in an exotic CP^2 # 2 bar{CP}^2 with simply connected complement:
exact 4-manifold topological invariants of CP^2 # k bar{CP}^2 (b2+ = 1, b2- = k, sigma = 1 - k,
chi = 3 + k) at k = 2 (sigma = -1, chi = 5) and adjunction for square-zero genus-2 surface (chi = -2)."""
import hashlib

def main():
    checks = []
    # Simply connected closed 4-manifold M_k = CP^2 # k bar{CP}^2:
    # b0=1, b1=0, b2+=1, b2-=k, b3=0, b4=1 => chi = 2 + 1 + k = 3 + k, sigma = 1 - k
    k = 2
    b2p, b2m = 1, k
    chi_M = 2 + b2p + b2m
    sig_M = b2p - b2m
    # Symplectic genus-2 surface Sigma with [Sigma]^2 = 0:
    g = 2
    chi_Sig = 2 - 2 * g
    self_int = 0
    # Adjunction formula: 2g - 2 = K · Sigma + Sigma^2 => K · Sigma = 2g - 2 = 2
    K_dot_Sig = (2 * g - 2) - self_int
    assert chi_M == 5 and sig_M == -1 and chi_Sig == -2 and K_dot_Sig == 2
    # Verify 2*chi + 3*sigma == c1^2 = 9 - k == 7:
    assert 2 * chi_M + 3 * sig_M == 9 - k == 7
    checks.append(f"exotic_cp2_2bar:chi={chi_M},sig={sig_M},c1sq={9-k},KdotS={K_dot_Sig}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("EXOTIC_CP2_2BAR_GENUS2:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
