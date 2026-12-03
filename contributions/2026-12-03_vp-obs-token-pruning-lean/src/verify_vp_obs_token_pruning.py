"""Exact-Q audit for arXiv:2612.03959 (Shiwen Wang, Pengxiang Zhao, Xing Li,
Xianzhi Yu, Yaoyuan Wang et al.):
VP-OBS Visual Token Pruning with Optimal Brain Surgeon:
OBS deletion-compensation quadratic error reduction over naive pruning and
exact attention-normalization reweighting conservation."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # 2-token quadratic Hessian H = [[5, 3], [3, 4]], det = 11 > 0
    # Deleting token 2 with value y0 = 2:
    # Naive pruning (dx = 0): loss = c * y0^2 = 4 * 4 = 16
    # OBS compensation (dx = -(b/a)*y0 = -6/5): loss = (c - b^2/a)*y0^2 = (11/5)*4 = 44/5 < 16!
    a, b, c, y0 = Fraction(5), Fraction(3), Fraction(4), Fraction(2)
    loss_naive = c * y0**2
    dx_opt = -(b / a) * y0
    loss_obs = a * dx_opt**2 + 2 * b * dx_opt * y0 + c * y0**2
    assert loss_naive == 16 and loss_obs == Fraction(44, 5)
    assert loss_naive - loss_obs == (b * y0)**2 / a == Fraction(36, 5) > 0
    checks.append(f"OBS_loss={loss_obs}<naive={loss_naive},saving={loss_naive - loss_obs}")

    # Attention normalization reweighting: (w1, w2, w3) = (1/2, 3/10, 1/5)
    # Prune token 3 and reweight retained tokens with alpha = 3/4, 1 - alpha = 1/4
    w1, w2, w3 = Fraction(1, 2), Fraction(3, 10), Fraction(1, 5)
    alpha = Fraction(3, 4)
    w1p, w2p = w1 + alpha * w3, w2 + (1 - alpha) * w3
    assert w1p + w2p == w1 + w2 + w3 == 1
    checks.append(f"attn_reweight_sum={w1p + w2p}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VP_OBS_TOKEN_PRUNING:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
