"""Exact-Q audit for arXiv:2612.01391 (Huihong Liang, Longtao Huang, Zhiyi Zeng, Youquan Wang, Dongxuan Jia, Shida Zhong):
EchoChat: An Intelligent Audio SoC Featuring an Ultra-Low Latency, Low-Power Keyword Spotting Accelerator:
exact integer verification of streaming KWS multi-frame latency L = W + (K - 1) * S:
for frame count K >= 2 and fixed window W, tightening hop stride (S1 < S2) strictly cuts KWS
end-to-end audio detection latency by exact (K - 1) * (S2 - S1) > 0!"""
import hashlib

def main():
    checks = []
    W, K = 32, 10
    for S1, S2 in ((8, 16), (4, 10), (10, 20)):
        L1 = W + (K - 1) * S1
        L2 = W + (K - 1) * S2
        assert L1 < L2
        assert L2 - L1 == (K - 1) * (S2 - S1)
    checks.append("echochat_kws_lat:hop_stride_savings=3/3")
    payload = "|".join(checks)
    print("ECHOCHAT_KWS_LAT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
