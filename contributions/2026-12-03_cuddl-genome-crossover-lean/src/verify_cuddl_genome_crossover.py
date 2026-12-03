"""Exact-Q audit for arXiv:2612.02693 (Tim Dortmann, Markus Vieth, Bertil Schmidt):
When Does a GPU Shorten All-Pairs Genome Comparison? End-to-End Modelling and Scaling with cuDDL:
exact rational verification of Amdahl/critical-path crossover between O(N) CPU gzip inflation
(c_1 * N) and O(N^2) all-pairs comparison (c_2 * N*(N-1)/2): GPU acceleration of the O(N^2)
stage dominates end-to-end runtime IF AND ONLY IF N > 1 + 2 * c_1 / c_2!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact quadratic vs linear critical-path crossover:
    # T_io(N) = c1 * N, T_cmp(N) = c2 * N * (N - 1) / 2.
    # T_cmp(N) > T_io(N)  <=>  c2 * (N - 1) > 2 * c1  <=>  N > 1 + 2*c1/c2!
    for c1, c2 in ((Fraction(10), Fraction(1)), (Fraction(50), Fraction(2)), (Fraction(100), Fraction(5))):
        thresh = 1 + 2 * c1 / c2
        n_below = int(thresh)
        n_above = n_below + 1
        assert c2 * n_below * (n_below - 1) / 2 <= c1 * n_below
        assert c2 * n_above * (n_above - 1) / 2 > c1 * n_above
    checks.append("cuddl_genome_crossover:exact_threshold=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("CUDDL_GENOME_CROSSOVER:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
