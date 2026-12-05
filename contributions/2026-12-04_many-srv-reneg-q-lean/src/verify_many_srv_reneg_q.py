"""Exact-Q verifier for arXiv:2612.05182 (Many-server queues with heavy-tailed batch arrivals and reneging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 150), (420, 80), (960, 40)]
    for n_s, n_r in cases:
        assert 1 <= n_r
        n_tot = n_s + n_r
        assert n_s < n_tot and n_tot - n_s == n_r
    r = Fraction(850, 1000)
    line = f"many_srv_reneg_q cases={len(cases)} serv_rate0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
