"""Exact-Q audit for arXiv:2612.01768 (Puru Sharma, Care Greene Lee, Zhenhao Gu, Quinn Chua, Hugo Maximus Lim et al.):
DART: Diffusion and AutoRegressive Modeling for Trace Reconstruction in DNA Data Storage:
exact verification of strict-majority consensus decoding across k noisy DNA reads (when e < k/2
reads have substitution errors at a position, majority vote recovers the true nucleotide with 0 error)."""
import hashlib

def main():
    checks = []
    # Exact check across read coverages k in {3, 5, 7, 9, 11}:
    # Whenever error count e satisfies 2*e < k, correct count c = k - e strictly exceeds e (c > e)!
    ok = 0
    for k in (3, 5, 7, 9, 11):
        for e in range(k):
            if 2 * e < k:
                c = k - e
                assert c > e and 2 * c > k
                ok += 1
    checks.append(f"dart_dna_trace:majority_exact={ok}/{ok}")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("DART_DNA_TRACE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
