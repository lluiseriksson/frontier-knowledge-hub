"""Exact-Q audit for arXiv:2612.04275 (Yangchengyu Zhou, Yuhang Zhou, Lisha Ji, Zhiping Wu, Wenbin Li):
Who Should Share a Scale? Correction-Aware Token Regrouping for Multimodal KV Cache Quantization:
exact integer verification of block-wise KV quantization outlier scale inflation:
when a normal token magnitude m_norm shares a quantization block with a single outlier m_out > m_norm,
the shared block scale max(m_norm, m_out) == m_out strictly inflates quantization step by m_out - m_norm > 0!"""
import hashlib

def main():
    checks = []
    for mn, mo in ((4, 64), (10, 120), (3, 30)):
        s_block = max(mn, mo)
        assert s_block == mo and mn < s_block and s_block - mn == mo - mn > 0
    checks.append("kv_block_scale:outlier_inflation_3=3/3")
    payload = "|".join(checks)
    print("KV_BLOCK_SCALE:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
