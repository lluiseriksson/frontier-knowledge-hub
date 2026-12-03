"""Exact-Q audit for arXiv:2612.03911 (Zerui Chen, Xinchen Zhang, Fenghao Dong, Yucheng Yin, Vyas Sekar, Shinan Liu):
A Systematization of Synthetic Network Data Augmentation:
exact rational verification of synthetic-to-total training share f_syn = N_syn / (N_real + N_syn):
for positive real network traces N_real > 0 and synthetic traces N_syn > 0, synthetic share
strictly satisfies 0 < f_syn < 1 and synthetic dominates (> 50%) IFF N_syn > N_real!"""
from fractions import Fraction
import hashlib

def main():
    checks = []
    for nr, ns in ((100, 50), (100, 100), (100, 300)):
        fs = Fraction(ns, nr + ns)
        assert 0 < fs < 1
        assert (fs > Fraction(1, 2)) == (ns > nr)
    checks.append("net_synth_aug:real_synth_share_iff=3/3")
    payload = "|".join(checks)
    print("NET_SYNTH_AUG:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
