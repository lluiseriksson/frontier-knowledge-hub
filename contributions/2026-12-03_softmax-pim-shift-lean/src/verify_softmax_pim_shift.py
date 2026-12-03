"""Exact-Q audit for arXiv:2612.04175 (Taewoon Kang, Namhun Kim, Jihun Lee, Murali Annavaram, Gunjae Koo):
SoftmaxPIM: An HBM-Based PIM Architecture for Accelerating GeMV-Softmax Execution Pipeline:
exact integer verification of numerically stable max-shifted Softmax logits s_i = x_i - m (m = max_j x_j):
1. All pairwise logit differences are strictly invariant: s_i - s_j == x_i - x_j;
2. Every shifted logit satisfies s_i <= 0 (preventing exp overflow), with at least one s_i == 0!"""
import hashlib

def main():
    checks = []
    for xs in ((12, -5, 19, 7), (-10, -2, -8, -2), (0, 0, 0, 0)):
        m = max(xs)
        ss = [x - m for x in xs]
        assert all(s <= 0 for s in ss) and 0 in ss
        for i in range(len(xs)):
            for j in range(len(xs)):
                assert ss[i] - ss[j] == xs[i] - xs[j]
    checks.append("softmax_pim_shift:invariance_and_nonpos=3/3")
    payload = "|".join(checks)
    print("SOFTMAX_PIM_SHIFT:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
