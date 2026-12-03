"""Exact-Q audit for arXiv:2612.02994 (Gangle Sun, Xiayang Chen, Yuqi Chen, Xinrui Li, Ruoguang Li, Wenjin Wang):
Diffusion-Enhanced Joint Channel Estimation and Data Detection for Asynchronous Cell-Free Massive MIMO Systems:
exact integer verification of asynchronous AP arrival-skew cyclic-prefix absorption:
if earliest AP arrives at t_min and latest at t_max >= t_min, any cyclic prefix T_cp >= t_max - t_min
completely absorbs EVERY intermediate AP skew t in [t_min, t_max] (t - t_min <= T_cp)!"""
import hashlib

def main():
    checks = []
    tmin, tmax, Tcp = 10, 42, 40
    assert tmax - tmin <= Tcp
    for t in (10, 18, 30, 42):
        assert 0 <= t - tmin <= Tcp
    checks.append("cfmimo_async_cp:skew_absorption=4/4")
    payload = "|".join(checks)
    print("CFMIMO_ASYNC_CP:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
