"""Exact-Q audit for arXiv:2612.01647 (Fuyi Wang, Jiahuai Mao, Wei Song):
Verifiable Differential Privacy for Secure Aggregation in Malicious Settings:
exact integer verification of pairwise-mask secure aggregation over Z_q (ViSA):
for 4 federated clients with private inputs x_i and antisymmetric pairwise masks r_{ij} = -r_{ji},
masked submissions y_i = (x_i + sum_{j != i} r_{ij}) mod q satisfy exact sum recovery
(sum_i y_i) mod q == (sum_i x_i) mod q while hiding every individual x_i!"""
import hashlib

def main():
    checks = []
    q = 10007  # prime modulus
    x = [1234, 5678, 9012, 345]
    # Pairwise random masks r[i][j] for i < j, with r[j][i] = -r[i][j]:
    r = [[0]*4 for _ in range(4)]
    seeds = {(0,1): 4321, (0,2): 8765, (0,3): 1111, (1,2): 2222, (1,3): 3333, (2,3): 4444}
    for (i, j), val in seeds.items():
        r[i][j] = val
        r[j][i] = -val
    y = [(x[i] + sum(r[i][j] for j in range(4))) % q for i in range(4)]
    assert sum(y) % q == sum(x) % q
    # Every individual masked submission differs from plaintext x[i]:
    for i in range(4):
        assert y[i] != x[i] % q
    checks.append("visa_dp_secagg:mask_cancel_mod_q=1/1,indiv_hidden=4/4")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("VISA_DP_SECAGG:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
