"""Exact-Q audit for arXiv:2612.00859 (Qingyuan Zheng, Min Ren, Saihui Hou, Huijia Wu, Weidong Liu et al.):
SPAR: Sparse-space Poisoning Attack on Retrieval-Augmented Generation Systems:
exact integer verification of top-k RAG context-window poisoning budget:
for top-k retrieved chunks split into k_pois + k_clean == k, strictly clean majority (2 * k_pois < k)
holds IFF clean passages strictly outnumber poisoned passages (k_pois < k_clean)!"""
import hashlib

def main():
    checks = []
    for k, kp in ((10, 2), (10, 4), (10, 5), (10, 7)):
        kc = k - kp
        assert kp + kc == k
        assert (2 * kp < k) == (kp < kc)
    checks.append("spar_rag_pois:clean_majority_iff=4/4")
    payload = "|".join(checks)
    print("SPAR_RAG_POIS:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
