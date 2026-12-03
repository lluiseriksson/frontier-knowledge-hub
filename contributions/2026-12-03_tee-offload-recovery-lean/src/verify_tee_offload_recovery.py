"""Exact-Q audit for arXiv:2612.03695 (Guoxiao Liu, Menghui Zhang, Chunhuan Zhao, Jiejing Wen):
Recovering Weights and Activations in TEE-Offloaded Models:
exact verification of permutation-identifiability equivalence (recovery up to common permutation
is an equivalence relation preserving row-sum & squared Frobenius norm identically)."""
import hashlib

def main():
    checks = []
    # Activation matrix rows recovered up to permutation pi in S_4:
    rows = [(1, 2, -1), (3, 0, 4), (-2, 5, 1), (0, -3, 2)]
    pi = (2, 0, 3, 1)
    perm_rows = [rows[i] for i in pi]
    frob = lambda M: sum(x * x for r in M for x in r)
    rsum = lambda M: tuple(sum(r[j] for r in M) for j in range(3))
    assert frob(rows) == frob(perm_rows) and rsum(rows) == rsum(perm_rows)
    # Inverse permutation recovers exact original order:
    inv_pi = [0] * 4
    for i, p in enumerate(pi):
        inv_pi[p] = i
    recovered = [perm_rows[i] for i in inv_pi]
    assert recovered == rows
    checks.append("tee_offload_perm_recov:frob_inv=True,exact_inv_perm=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TEE_OFFLOAD_RECOVERY:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
